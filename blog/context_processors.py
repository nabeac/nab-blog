from .models import Category
from .models import SiteSetting
def categories(request):
    return {
        "nav_categories": Category.objects.filter(status=True, parent=None)
    }



def site_context(request):
    settings = SiteSetting.objects.first()
    return {'site_settings': settings}