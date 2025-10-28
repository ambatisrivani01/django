import threading
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User

# --- SIGNAL RECEIVER ---
@receiver(post_save, sender=User)
def signal_receiver(sender, instance, created, **kwargs):
    print("\n[Signal Receiver Started]")
    print("Receiver Thread ID:", threading.get_ident())
    print("Receiver Thread Name:", threading.current_thread().name)
    print("[Signal Receiver Finished]\n")


# --- MAIN EXECUTION ---
def create_user():
    print("[Main Function Started]")
    print("Main Thread ID:", threading.get_ident())
    print("Main Thread Name:", threading.current_thread().name)

    # This will trigger the post_save signal
    User.objects.create(username="thread_test_user")

    print("[Main Function Finished]")


# Run the test
if __name__ == "__main__":
    create_user()
