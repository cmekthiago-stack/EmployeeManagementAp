from django.contrib import admin
from django.utils.html import format_html
from .models import Employee

@admin.action(description='Mark selected employees as Approved')
def make_approved(modeladmin, request, queryset):
    queryset.update(status='approved')

@admin.action(description='Mark selected employees as Nullified')
def make_nullified(modeladmin, request, queryset):
    queryset.update(status='nullified')

@admin.action(description='Mark selected employees as Pending')
def make_pending(modeladmin, request, queryset):
    queryset.update(status='pending')

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('employee_name', 'employee_email', 'colored_status')
    list_filter = ('status',)
    search_fields = ('employee_name', 'employee_email')
    actions = [make_approved, make_nullified, make_pending]

    @admin.display(description='Status')
    def colored_status(self, obj):
        if obj.status == 'approved':
            color = 'green'
        elif obj.status == 'nullified':
            color = 'red'
        else:
            color = 'gray'
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 5px;">{}</span>',
            color,
            obj.get_status_display(),
        )

admin.site.register(Employee, EmployeeAdmin)
