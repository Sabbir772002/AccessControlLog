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
        log_message = f"[{timestamp}] - CREATE: Access log created for card {instance.card_id}. Status: {status}.\n"
        
        # Get the base directory (where manage.py is located)
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        log_file = os.path.join(base_dir, 'system_events.log')
        
        # Use subprocess to append to log file
        if os.name == 'nt':  # Windows
            subprocess.run(['cmd', '/c', f'echo {log_message.strip()} >> "{log_file}"'], shell=True)
        else:  # Unix/Linux
            subprocess.run(['sh', '-c', f'echo "{log_message.strip()}" >> "{log_file}"'])


@receiver(post_delete, sender=AccessLog)
def log_access_deleted(sender, instance, **kwargs):
    """Log access log deletion to system_events.log using subprocess"""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_message = f"[{timestamp}] - DELETE: Access log (ID: {instance.id}) for card {instance.card_id} was deleted.\n"
    
    # Get the base directory (where manage.py is located)
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    log_file = os.path.join(base_dir, 'system_events.log')
    
    # Use subprocess to append to log file
    if os.name == 'nt':  # Windows
        subprocess.run(['cmd', '/c', f'echo {log_message.strip()} >> "{log_file}"'], shell=True)
    else:  # Unix/Linux
        subprocess.run(['sh', '-c', f'echo "{log_message.strip()}" >> "{log_file}"'])
