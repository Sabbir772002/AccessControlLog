from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import AccessLog
import subprocess
from datetime import datetime
import os


@receiver(post_save, sender=AccessLog)
def log_access_created(sender, instance, created, **kwargs):
    """Log access log creation to system_events.log using subprocess"""
    if created:
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        status = 'GRANTED' if instance.access_granted else 'DENIED'
        log_message = f"[{timestamp}] - CREATE: Access log created for card {instance.card_id}. Status: {status}."
        
        # Get the base directory (where manage.py is located)
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        log_file = os.path.join(base_dir, 'system_events.log')
        
        try:
            # Use subprocess to append to log file
            if os.name == 'nt':  # Windows
                # Use PowerShell's Add-Content for better handling
                ps_command = f'Add-Content -Path "{log_file}" -Value "{log_message}"'
                subprocess.run(['powershell', '-Command', ps_command], check=False, capture_output=True)
            else:  # Unix/Linux
                subprocess.run(['sh', '-c', f'echo "{log_message}" >> "{log_file}"'], check=False)
        except Exception as e:
            # Fallback to direct file write if subprocess fails
            with open(log_file, 'a') as f:
                f.write(log_message + '\n')


@receiver(post_delete, sender=AccessLog)
def log_access_deleted(sender, instance, **kwargs):
    """Log access log deletion to system_events.log using subprocess"""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_message = f"[{timestamp}] - DELETE: Access log (ID: {instance.id}) for card {instance.card_id} was deleted."
    
    # Get the base directory (where manage.py is located)
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    log_file = os.path.join(base_dir, 'system_events.log')
    
    try:
        # Use subprocess to append to log file
        if os.name == 'nt':  # Windows
            # Use PowerShell's Add-Content for better handling
            ps_command = f'Add-Content -Path "{log_file}" -Value "{log_message}"'
            subprocess.run(['powershell', '-Command', ps_command], check=False, capture_output=True)
        else:  # Unix/Linux
            subprocess.run(['sh', '-c', f'echo "{log_message}" >> "{log_file}"'], check=False)
    except Exception as e:
        # Fallback to direct file write if subprocess fails
        with open(log_file, 'a') as f:
            f.write(log_message + '\n')
