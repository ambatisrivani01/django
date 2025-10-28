import threading
import time
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User

# --- SIGNAL RECEIVER ---
@receiver(post_save, sender=User)
def signal_receiver(sender, instance, created, **kwargs):
    print("\n[Signal Receiver Started]")
    print("Receiver running on Thread ID:", threading.get_ident())
    print("Receiver Thread Name:", threading.current_thread().name)
    time.sleep(3)  # Simulate a slow operation
    print("[Signal Receiver Finished]\n")


# --- MAIN LOGIC ---
def main():
    print("[Main Started]")
    print("Main Thread ID:", threading.get_ident())
    print("Main Thread Name:", threading.current_thread().name)

    start = time.time()
    User.objects.create(username="sync_test_user")  # Triggers post_save
    end = time.time()

    print(f"[Main Finished] — Total time taken: {end - start:.2f} seconds")


if __name__ == "__main__":
    main()
