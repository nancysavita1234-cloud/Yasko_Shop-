from django.contrib import admin
from .models import Product, Cart, Order, Inverter, Contract,Category

# Register models
admin.site.register(Product)
admin.site.register(Cart)
admin.site.register(Order)
#admin.site.register(Inverter)
#admin.site.register(Contact)



admin.site.register(Category)

@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'message', 'created_at')
    search_fields = ('name', 'phone')
    list_filter = ('created_at',)
