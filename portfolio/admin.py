from django.contrib import admin
from .models import Profile, Skill, Project, Experience, Education, Certification, ContactMessage

admin.site.site_header = "Portfolio Control Panel"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage your public portfolio"


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Personal information", {"fields": ("full_name", "professional_title", "tagline", "profile_photo", "about")}),
        ("Contact and availability", {"fields": ("email", "phone", "location", "availability")}),
        ("Online profiles", {"fields": ("github_url", "linkedin_url", "website_url", "resume")}),
    )
    def has_add_permission(self, request):
        return not Profile.objects.exists()


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "proficiency", "display_order")
    list_editable = ("proficiency", "display_order")
    list_filter = ("category",)
    search_fields = ("name", "category")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "featured", "display_order")
    list_editable = ("featured", "display_order")
    list_filter = ("featured",)
    search_fields = ("title", "description", "technologies")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "organization", "start_date", "end_date", "currently_working")
    list_filter = ("currently_working",)
    search_fields = ("role", "organization")


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "start_year", "end_year")
    search_fields = ("qualification", "institution", "field_of_study")


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("name", "issuer", "issue_date")
    search_fields = ("name", "issuer")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "received_at", "is_read")
    list_filter = ("is_read", "received_at")
    list_editable = ("is_read",)
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "received_at")
