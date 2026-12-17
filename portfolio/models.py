from django.db import models
from django.utils import timezone


class Profile(models.Model):
    full_name = models.CharField(max_length=120, default="Your Name")
    professional_title = models.CharField(max_length=180, default="Student | Developer | AI Enthusiast")
    tagline = models.CharField(max_length=220, blank=True, help_text="A short sentence shown on the home page.")
    profile_photo = models.ImageField(upload_to="profile/", blank=True, null=True)
    resume = models.FileField(upload_to="resume/", blank=True, null=True, help_text="Upload a PDF resume.")
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=120, blank=True)
    about = models.TextField(blank=True)
    availability = models.CharField(max_length=120, blank=True, help_text="Example: Open to internships")
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    website_url = models.URLField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.full_name

    def save(self, *args, **kwargs):
        # Keep one public profile record; update the existing record if another is saved.
        if not self.pk and Profile.objects.exists():
            self.pk = Profile.objects.first().pk
        super().save(*args, **kwargs)


class Skill(models.Model):
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=80, blank=True, help_text="Example: Programming, Web, AI/ML")
    proficiency = models.PositiveSmallIntegerField(default=75, help_text="Enter a number from 0 to 100.")
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=140)
    description = models.TextField()
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    technologies = models.CharField(max_length=250, blank=True, help_text="Separate technologies with commas.")
    project_url = models.URLField(blank=True)
    source_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-featured", "title"]

    def __str__(self):
        return self.title


class Experience(models.Model):
    role = models.CharField(max_length=140)
    organization = models.CharField(max_length=140)
    location = models.CharField(max_length=120, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    currently_working = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-start_date", "display_order"]

    def __str__(self):
        return f"{self.role} — {self.organization}"


class Education(models.Model):
    qualification = models.CharField(max_length=140)
    institution = models.CharField(max_length=160)
    field_of_study = models.CharField(max_length=140, blank=True)
    start_year = models.PositiveIntegerField(blank=True, null=True)
    end_year = models.PositiveIntegerField(blank=True, null=True)
    grade = models.CharField(max_length=60, blank=True)
    details = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-end_year", "display_order"]

    def __str__(self):
        return f"{self.qualification} — {self.institution}"


class Certification(models.Model):
    name = models.CharField(max_length=160)
    issuer = models.CharField(max_length=140, blank=True)
    issue_date = models.DateField(blank=True, null=True)
    credential_url = models.URLField(blank=True)
    description = models.CharField(max_length=240, blank=True)

    class Meta:
        ordering = ["-issue_date", "name"]

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=160, blank=True)
    message = models.TextField()
    received_at = models.DateTimeField(default=timezone.now)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-received_at"]

    def __str__(self):
        return f"{self.name} — {self.subject or 'No subject'}"
