from django.contrib import admin
from .models import General, Machine, CNCSystem, Option

@admin.register(General)
class GeneralAdmin(admin.ModelAdmin):
    list_display = ['id', 'usdrub']
    
    def has_delete_permission(self, request, obj=None):
        return False

class CNCSystemInline(admin.TabularInline):
    model = CNCSystem
    extra = 0
    fields = ['name', 'base_price', 'lead_time', 'risks']
    can_delete = True
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related('machine')

class OptionInline(admin.TabularInline):
    model = Option
    extra = 0
    fields = ['name', 'base_price', 'lead_time', 'risks']
    can_delete = True
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related('machine')

@admin.register(Machine)
class MachineAdmin(admin.ModelAdmin):
    list_display = ['name', 'weight', 'base_price', 'lead_time', 'transport', 'profit', 'risks', 'display_price']
    list_editable = ['transport', 'profit', 'risks']
    readonly_fields = ['price']
    inlines = [CNCSystemInline, OptionInline]
    search_fields = ['name']
    
    def display_price(self, obj):
        if obj.price:
            return f"{obj.price} ₽"
        return "—"
    display_price.short_description = "Цена"
    
    def get_fieldsets(self, request, obj=None):
        fieldsets = [
            ('Основная информация', {
                'fields': ['name', 'weight', 'base_price', 'lead_time']
            }),
            ('Настройки расчета', {
                'fields': ['transport', 'profit', 'risks'],
                'description': 'Эти поля обязательны для расчета цены'
            }),
        ]
        if obj:
            fieldsets.append(('Результат', {
                'fields': ['price'],
                'description': 'Цена автоматически рассчитывается при сохранении'
            }))
        
        return fieldsets
    
    def save_model(self, request, obj, form, change):
        if not General.objects.exists():
            self.message_user(
                request, 
                'Сначала создайте курс валют в разделе "General"', 
                level='ERROR'
            )
            return
        super().save_model(request, obj, form, change)

class BaseWithCurrencyCheck:
    def save_model(self, request, obj, form, change):
        if not General.objects.exists():
            self.message_user(
                request, 
                'Сначала создайте курс валют в разделе "General"', 
                level='ERROR'
            )
            return
        super().save_model(request, obj, form, change)

@admin.register(CNCSystem)
class CNCSystemAdmin(BaseWithCurrencyCheck, admin.ModelAdmin):
    list_display = ['name', 'machine', 'base_price', 'lead_time', 'risks', 'display_price']
    list_editable = ['risks']
    list_filter = ['machine']
    readonly_fields = ['price']
    search_fields = ['name', 'machine__name']
    
    def display_price(self, obj):
        if obj.price:
            return f"{obj.price} ₽"
        return "—"
    display_price.short_description = "Цена"
    
    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        form.base_fields['machine'].required = True
        return form
    
    def get_fieldsets(self, request, obj=None):
        fieldsets = [
            ('Привязка к станку', {
                'fields': ['machine'],
                'description': 'Выберите станок, для которого добавляется ЧПУ'
            }),
            ('Информация о ЧПУ', {
                'fields': ['name', 'base_price', 'lead_time', 'risks']
            }),
        ]
        
        if obj:
            fieldsets.append(('Результат', {
                'fields': ['price']
            }))
        
        return fieldsets

@admin.register(Option)
class OptionAdmin(BaseWithCurrencyCheck, admin.ModelAdmin):
    list_display = ['name', 'machine', 'base_price', 'lead_time', 'risks', 'display_price']
    list_editable = ['risks']
    list_filter = ['machine']
    readonly_fields = ['price']
    search_fields = ['name', 'machine__name']
    
    def display_price(self, obj):
        if obj.price:
            return f"{obj.price} ₽"
        return "—"
    display_price.short_description = "Цена"
    
    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        form.base_fields['machine'].required = True
        return form
    
    def get_fieldsets(self, request, obj=None):
        fieldsets = [
            ('Привязка к станку', {
                'fields': ['machine'],
                'description': 'Выберите станок, для которого добавляется опция'
            }),
            ('Информация об опции', {
                'fields': ['name', 'base_price', 'lead_time', 'risks']
            }),
        ]
        
        if obj:
            fieldsets.append(('Результат', {
                'fields': ['price']
            }))
        return fieldsets