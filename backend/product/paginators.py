
from django.core.paginator import Paginator

class CustomPaginator(Paginator):
    def __init__(self, object_list, per_page, orphans=0, allow_empty_first_page=True):
        super().__init__(object_list, per_page, orphans, allow_empty_first_page)
        # Add custom logic here if needed

    # Override methods if necessary
    def get_page(self, number):
        # Custom logic for getting a page
        return super().get_page(number)