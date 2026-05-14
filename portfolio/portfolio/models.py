from django.db import models

class Project(models.Model):
    """AutoCAD project model to showcase work"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=100, choices=[
        ('architectural', 'Architectural Drawing'),
        ('mechanical', 'Mechanical Design'),
        ('electrical', 'Electrical Layout'),
        ('civil', 'Civil Engineering'),
        ('3d_model', '3D Modeling'),
        ('floor_plan', 'Floor Plan'),
    ], default='architectural')
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    client = models.CharField(max_length=200, blank=True)
    completion_date = models.DateField(blank=True, null=True)
    tools_used = models.CharField(max_length=300, blank=True, help_text="e.g. AutoCAD, Revit, SketchUp")
    duration = models.CharField(max_length=100, blank=True, help_text="e.g. 3 weeks")
    project_url = models.URLField(blank=True, help_text="Link to Behance/Dribbble")
    delivery_format = models.CharField(max_length=200, blank=True, help_text="e.g. DWG, PDF, 3D Model")
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title

    def get_tools_list(self):
        if self.tools_used:
            return [tool.strip() for tool in self.tools_used.split(',')]
        return []


class Skill(models.Model):
    """Skills with proficiency level"""
    name = models.CharField(max_length=100)
    proficiency = models.IntegerField(default=80, help_text="Proficiency level 0-100")
    icon = models.CharField(max_length=50, blank=True, help_text="Icon class name")
    category = models.CharField(max_length=50, choices=[
        ('software', 'Software'),
        ('technical', 'Technical'),
        ('design', 'Design'),
    ], default='software')
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.name


class Testimonial(models.Model):
    """Client testimonials"""
    name = models.CharField(max_length=200)
    position = models.CharField(max_length=200, blank=True)
    company = models.CharField(max_length=200, blank=True)
    content = models.TextField()
    image = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    rating = models.IntegerField(default=5, choices=[(i, i) for i in range(1, 6)])
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.company}"


class ContactMessage(models.Model):
    """Contact form submissions"""
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=300)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.subject}"


class SiteSettings(models.Model):
    """Portfolio site settings"""
    name = models.CharField(max_length=200, default="Your Name")
    title = models.CharField(max_length=300, default="AutoCAD Designer & Drafter")
    bio = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=200, blank=True)
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    resume = models.FileField(upload_to='resume/', blank=True, null=True)
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    years_experience = models.IntegerField(default=5)
    projects_completed = models.IntegerField(default=50)
    happy_clients = models.IntegerField(default=30)
    
    class Meta:
        verbose_name_plural = "Site Settings"
    
    def __str__(self):
        return self.name
