from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse, Http404, FileResponse
from django.db import transaction
from django.contrib import messages
from django.utils import timezone
import io

from .models import SecureFile
from .utils import CryptoManager

class SenderView(LoginRequiredMixin, View):
    template_name = 'sender.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        uploaded_file = request.FILES.get('file')
        if not uploaded_file:
            messages.error(request, "Please select a file to upload.")
            return redirect('sender')

        try:
            # 1. Read file into memory
            file_data = uploaded_file.read()

            # 2. Generate Key & Encrypt
            key = CryptoManager.generate_key()
            encrypted_data = CryptoManager.encrypt_data(file_data, key)

            # 3. Save to DB
            secure_file = SecureFile.objects.create(
                sender=request.user,
                file_name=uploaded_file.name,
                encrypted_content=encrypted_data,
                encryption_key=key
            )
            
            # Pass the code to the template context
            context = {
                'success': True,
                'access_code': secure_file.access_code,
                'file_name': secure_file.file_name
            }
            return render(request, self.template_name, context)

        except Exception as e:
            messages.error(request, f"Encryption failed: {str(e)}")
            return redirect('sender')


class ReceiverView(View):
    template_name = 'receiver.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        code = request.POST.get('access_code')
        
        # Start Atomic Transaction to prevent race conditions
        with transaction.atomic():
            try:
                # select_for_update() locks the row until the transaction finishes
                secure_file = SecureFile.objects.select_for_update().get(access_code=code)
            except SecureFile.DoesNotExist:
                messages.error(request, "Invalid access code.")
                return redirect('receiver')

            if secure_file.is_downloaded:
                messages.error(request, "This file has already been accessed and destroyed.")
                return redirect('receiver')

            # 1. Decrypt Data
            try:
                decrypted_data = CryptoManager.decrypt_data(
                    bytes(secure_file.encrypted_content), 
                    bytes(secure_file.encryption_key)
                )
            except Exception:
                messages.error(request, "Decryption error. Data may be corrupted.")
                return redirect('receiver')

            # 2. Mark as downloaded immediately (One-Time-View Policy)
            secure_file.is_downloaded = True
            secure_file.downloaded_at = timezone.now()
            
            # Optional: Delete content from DB to strictly enforce policy
            # secure_file.encrypted_content = b'' 
            # secure_file.encryption_key = b''
            secure_file.save()

            # 3. Serve the file
            response = HttpResponse(decrypted_data, content_type='application/octet-stream')
            response['Content-Disposition'] = f'attachment; filename="{secure_file.file_name}"'
            return response


class HistoryView(LoginRequiredMixin, View):
    template_name = 'history.html'

    def get(self, request):
        files = SecureFile.objects.filter(sender=request.user)
        return render(request, self.template_name, {'files': files})