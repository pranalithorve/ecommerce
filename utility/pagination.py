class PaginationMixin():
    RECORDS_PER_PAGE = 10
    def __init__(self, Model, model_name):
        self.Model = Model
        self.model_name = model_name
        self.current_page = 1
        self.total_items = 0

    def list(self, current_page):
        total = self.Model.objects.count()
        self.current_page = current_page
        records = self.retrive_result(current_page)
        next_page = self.is_next_page_present()
    
    def retrive_result(self):
        self.current_page = 1

