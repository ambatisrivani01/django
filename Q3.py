from django.db import models, transaction
from django.db.models.signals import post_save
from django.dispatch import receiver

# --- MODELS ---
class Author(models.Model):
    name = models.CharField(max_length=100)


class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)


# --- SIGNAL RECEIVER ---
@receiver(post_save, sender=Author)
def create_book_for_author(sender, instance, created, **kwargs):
    if created:
        print("Signal triggered → Creating Book...")
        Book.objects.create(title=f"Book by {instance.name}", author=instance)
        print("Book created inside signal!")


# --- MAIN TEST LOGIC ---
def test_signal_transaction():
    try:
        with transaction.atomic():  # open atomic block
            print("Transaction started!")
            author = Author.objects.create(name="Alice")
            print("Author created!")
            # The signal above creates a Book automatically
            raise Exception("Simulated Error → Rolling back transaction!")
    except Exception as e:
        print("Caught Exception:", e)

    print("\nChecking what's in the database:")
    print("Authors:", list(Author.objects.values_list("name", flat=True)))
    print("Books:", list(Book.objects.values_list("title", flat=True)))


# --- RUN THE TEST ---
if __name__ == "__main__":
    test_signal_transaction()
