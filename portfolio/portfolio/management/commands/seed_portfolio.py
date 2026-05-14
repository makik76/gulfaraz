"""
Management command to seed the portfolio with real AutoCAD project data.
Usage: python manage.py seed_portfolio
"""
from datetime import date
from django.core.management.base import BaseCommand
from portfolio.models import Project, Skill, Testimonial, SiteSettings


class Command(BaseCommand):
    help = 'Seed portfolio with professional AutoCAD project data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding portfolio data...\n')
        self._seed_settings()
        self._seed_projects()
        self._seed_skills()
        self._seed_testimonials()
        self.stdout.write(self.style.SUCCESS('Portfolio seeded successfully!'))

    def _seed_settings(self):
        settings, created = SiteSettings.objects.get_or_create(pk=1)
        settings.name = "GUL FARAZ"
        settings.title = "Professional AutoCAD Designer & CAD Drafter"
        settings.bio = (
            "I am a professional AutoCAD designer with 5+ years of experience specializing in "
            "architectural drawings, mechanical designs, floor plans, electrical layouts, and 3D modeling. "
            "I deliver precise, industry-standard technical drawings that help clients bring their projects "
            "to life. From residential homes to commercial complexes, I provide complete CAD solutions "
            "with fast turnaround and unlimited revisions."
        )
        settings.email = "gulfaraz@gmail.com"
        settings.phone = "+92 348 7048770"
        settings.location = "Pakistan"
        settings.years_experience = 5
        settings.projects_completed = 100
        settings.happy_clients = 50
        settings.save()
        self.stdout.write(self.style.SUCCESS('  Site settings updated'))

    def _seed_projects(self):
        Project.objects.all().delete()

        projects = [
            {
                'title': 'Al-Noor Mosque Expansion',
                'description': (
                    'Complete architectural drawings for a mosque expansion project including prayer hall '
                    'layout, minaret elevation, ablution area floor plans, parking layout, and structural '
                    'sections. The design accommodates 2000+ worshippers with separate halls for men and women. '
                    'Detailed construction drawings with dimensions, material specifications, and section details.'
                ),
                'category': 'architectural',
                'client': 'Islamic Foundation Trust',
                'completion_date': date(2025, 11, 15),
                'tools_used': 'AutoCAD 2D, AutoCAD Architecture',
                'duration': '4 weeks',
                'delivery_format': 'DWG, PDF, Printed Sets',
                'is_featured': True,
            },
            {
                'title': 'Gulberg Heights - 10 Marla Floor Plans',
                'description': (
                    'Comprehensive floor plan design for a modern 10-marla residential house in Gulberg. '
                    'Includes ground floor, first floor, and basement layouts with room dimensions, door/window '
                    'schedules, furniture placement, and circulation patterns. Complete with electrical and '
                    'plumbing rough-in locations.'
                ),
                'category': 'floor_plan',
                'client': 'Gulberg Properties',
                'completion_date': date(2025, 10, 20),
                'tools_used': 'AutoCAD 2D',
                'duration': '2 weeks',
                'delivery_format': 'DWG, PDF',
                'is_featured': True,
            },
            {
                'title': 'HVAC Duct Layout - Commercial Plaza',
                'description': (
                    'Detailed HVAC ductwork layout for a 5-story commercial plaza. Includes supply and return '
                    'duct sizing, diffuser placement, equipment schedules, refrigerant piping, and coordination '
                    'with structural and electrical systems. Designed per ASHRAE standards with energy-efficient '
                    'zoning for each floor.'
                ),
                'category': 'mechanical',
                'client': 'CoolTech Engineering',
                'completion_date': date(2025, 9, 5),
                'tools_used': 'AutoCAD Mechanical, AutoCAD MEP',
                'duration': '3 weeks',
                'delivery_format': 'DWG, PDF, Equipment Schedule (Excel)',
                'is_featured': True,
            },
            {
                'title': 'Steel Truss Bridge - Structural Detail',
                'description': (
                    'Structural detail drawings for a 30-meter steel truss bridge. Includes truss member sizing, '
                    'gusset plate details, anchor bolt layouts, welding symbols, and foundation plan. Complete '
                    'with bill of quantities and material takeoff for fabrication.'
                ),
                'category': 'civil',
                'client': 'Punjab Highway Authority',
                'completion_date': date(2025, 8, 12),
                'tools_used': 'AutoCAD 2D, Civil 3D',
                'duration': '5 weeks',
                'delivery_format': 'DWG, PDF, BOQ (Excel)',
                'is_featured': True,
            },
            {
                'title': 'Modern Kitchen 3D Visualization',
                'description': (
                    'Photo-realistic 3D model and rendering of a modern modular kitchen design. Includes '
                    'cabinet layout, countertop design, appliance placement, lighting plan, and material '
                    'finishes. Multiple camera angles showing different views with realistic textures and lighting.'
                ),
                'category': '3d_model',
                'client': 'HomeStyle Interiors',
                'completion_date': date(2025, 12, 1),
                'tools_used': 'AutoCAD 3D, SketchUp, V-Ray',
                'duration': '10 days',
                'delivery_format': '3D Model (DWG), Rendered Images (JPG/PNG)',
                'is_featured': True,
            },
            {
                'title': 'Shopping Mall Electrical Plan',
                'description': (
                    'Complete electrical layout for a 3-floor shopping mall. Includes power distribution '
                    'single-line diagram, lighting layout with lux calculations, emergency lighting plan, '
                    'fire alarm system layout, CCTV camera placement, and panel schedules. Designed per '
                    'local electrical code requirements.'
                ),
                'category': 'electrical',
                'client': 'Mega Mall Developers',
                'completion_date': date(2025, 7, 25),
                'tools_used': 'AutoCAD Electrical',
                'duration': '4 weeks',
                'delivery_format': 'DWG, PDF, Panel Schedules (Excel)',
                'is_featured': True,
            },
            {
                'title': '5-Marla House Complete Design',
                'description': (
                    'Full architectural design package for a 5-marla residential house. Includes site plan, '
                    'ground floor plan, first floor plan, roof plan, all four elevations, two cross-sections, '
                    'staircase detail, bathroom details, and kitchen layout. Ready for construction submission.'
                ),
                'category': 'architectural',
                'client': 'Private Client',
                'completion_date': date(2026, 1, 10),
                'tools_used': 'AutoCAD 2D',
                'duration': '2 weeks',
                'delivery_format': 'DWG, PDF, Printed A1 Sheets',
                'is_featured': False,
            },
            {
                'title': 'Industrial Gear Assembly Drawing',
                'description': (
                    'Precision mechanical assembly drawing for a helical gear reduction unit. Includes '
                    'exploded view, individual part drawings with GD&T tolerances, bill of materials, '
                    'shaft-bearing arrangement, and housing detail. All dimensions per ISO standards.'
                ),
                'category': 'mechanical',
                'client': 'Precision Parts Co.',
                'completion_date': date(2025, 6, 18),
                'tools_used': 'AutoCAD Mechanical',
                'duration': '2 weeks',
                'delivery_format': 'DWG, PDF, BOM (Excel)',
                'is_featured': False,
            },
            {
                'title': 'DHA Luxury Villa Floor Plan',
                'description': (
                    'Premium floor plan design for a 1-kanal luxury villa in DHA. Features 5 bedrooms, '
                    'home theater, swimming pool layout, double-height lounge, servant quarters, and '
                    'landscaping plan. Includes furniture layout and interior finish schedule.'
                ),
                'category': 'floor_plan',
                'client': 'DHA Builders',
                'completion_date': date(2025, 5, 30),
                'tools_used': 'AutoCAD 2D, AutoCAD Architecture',
                'duration': '3 weeks',
                'delivery_format': 'DWG, PDF, 3D Walkthrough',
                'is_featured': False,
            },
            {
                'title': 'Water Supply Network Layout',
                'description': (
                    'Water supply distribution network design for a new residential colony. Includes pipe '
                    'sizing calculations, node pressure analysis, valve placement, hydrant locations, '
                    'overhead tank design, and profile drawings. Designed for 500+ household connections.'
                ),
                'category': 'civil',
                'client': 'City Development Authority',
                'completion_date': date(2025, 4, 22),
                'tools_used': 'AutoCAD 2D, Civil 3D, EPANET',
                'duration': '6 weeks',
                'delivery_format': 'DWG, PDF, Calculation Sheets',
                'is_featured': False,
            },
            {
                'title': 'Corporate Office 3D Interior Model',
                'description': (
                    '3D interior model of a modern corporate office spanning 5000 sq ft. Includes reception '
                    'area, open workstations, conference rooms, CEO cabin, pantry, and server room layout. '
                    'Rendered with realistic office furniture, lighting, and material finishes.'
                ),
                'category': '3d_model',
                'client': 'Corporate Solutions Pvt. Ltd.',
                'completion_date': date(2026, 1, 28),
                'tools_used': 'AutoCAD 3D, SketchUp Pro, Lumion',
                'duration': '2 weeks',
                'delivery_format': '3D Model, Rendered Images, Video Walkthrough',
                'is_featured': False,
            },
            {
                'title': 'Factory Power Distribution Layout',
                'description': (
                    'Complete electrical power distribution drawing for a textile factory. Includes main '
                    'switchgear layout, motor control center (MCC) design, cable tray routing, earthing '
                    'system layout, load calculations, and generator backup wiring. Designed for 500 KVA load.'
                ),
                'category': 'electrical',
                'client': 'Industrial Zone Corp.',
                'completion_date': date(2025, 3, 15),
                'tools_used': 'AutoCAD Electrical',
                'duration': '3 weeks',
                'delivery_format': 'DWG, PDF, Load Schedule (Excel)',
                'is_featured': False,
            },
        ]

        for p in projects:
            Project.objects.create(**p)
        self.stdout.write(self.style.SUCCESS(f'  {len(projects)} projects created'))

    def _seed_skills(self):
        Skill.objects.all().delete()

        skills = [
            {'name': 'AutoCAD 2D', 'proficiency': 98, 'icon': 'fas fa-drafting-compass', 'category': 'software', 'order': 1},
            {'name': 'AutoCAD 3D', 'proficiency': 92, 'icon': 'fas fa-cube', 'category': 'software', 'order': 2},
            {'name': 'AutoCAD Architecture', 'proficiency': 90, 'icon': 'fas fa-layer-group', 'category': 'software', 'order': 3},
            {'name': 'AutoCAD Mechanical', 'proficiency': 88, 'icon': 'fas fa-cogs', 'category': 'software', 'order': 4},
            {'name': 'SketchUp Pro', 'proficiency': 85, 'icon': 'fas fa-cube', 'category': 'software', 'order': 5},
            {'name': 'Architectural Drafting', 'proficiency': 96, 'icon': 'fas fa-building', 'category': 'technical', 'order': 6},
            {'name': 'Floor Plan Design', 'proficiency': 95, 'icon': 'fas fa-home', 'category': 'technical', 'order': 7},
            {'name': 'Technical Drawing', 'proficiency': 94, 'icon': 'fas fa-ruler-combined', 'category': 'technical', 'order': 8},
            {'name': 'Blueprint Reading', 'proficiency': 97, 'icon': 'fas fa-vector-square', 'category': 'technical', 'order': 9},
            {'name': 'Structural Design', 'proficiency': 88, 'icon': 'fas fa-project-diagram', 'category': 'design', 'order': 10},
        ]

        for s in skills:
            Skill.objects.create(**s)
        self.stdout.write(self.style.SUCCESS(f'  {len(skills)} skills created'))

    def _seed_testimonials(self):
        Testimonial.objects.all().delete()

        testimonials = [
            {
                'name': 'Ahmed Raza',
                'position': 'Project Manager',
                'company': 'BuildRight Construction',
                'content': (
                    'Gul Faraz delivered exceptional architectural drawings for our residential project. '
                    'The floor plans were precise, well-dimensioned, and ready for construction submission. '
                    'His attention to detail saved us revision costs on site. Highly recommended for any CAD work!'
                ),
                'rating': 5,
            },
            {
                'name': 'Sara Khan',
                'position': 'Interior Designer',
                'company': 'HomeStyle Interiors',
                'content': (
                    'Amazing 3D visualization work! The kitchen and living room renders looked incredibly realistic. '
                    'My client approved the design immediately after seeing the 3D walkthrough. Fast delivery '
                    'and very professional communication throughout the project.'
                ),
                'rating': 5,
            },
            {
                'name': 'Usman Ali',
                'position': 'Civil Engineer',
                'company': 'Infrastructure Development Corp.',
                'content': (
                    'We hired Gul Faraz for our bridge structural detail drawings and he delivered beyond expectations. '
                    'Every weld symbol, dimension, and GD&T callout was spot-on. His mechanical drawing skills '
                    'are truly top-notch. Will definitely use his services for future projects.'
                ),
                'rating': 5,
            },
            {
                'name': 'Fatima Noor',
                'position': 'Architect',
                'company': 'DesignHub Studios',
                'content': (
                    'I needed urgent floor plans for a 10-marla house and Gul Faraz completed the entire package '
                    'in just one week. Ground floor, first floor, elevations, sections - everything was perfect. '
                    'His pricing is very reasonable compared to others in the market.'
                ),
                'rating': 5,
            },
            {
                'name': 'Hassan Mehmood',
                'position': 'Electrical Contractor',
                'company': 'PowerLine Solutions',
                'content': (
                    'The electrical layout drawings for our factory project were flawless. Panel schedules, '
                    'cable sizing, and load calculations - all done professionally per local codes. '
                    'Gul Faraz understands MEP requirements like no other CAD designer I have worked with.'
                ),
                'rating': 5,
            },
        ]

        for t in testimonials:
            Testimonial.objects.create(**t)
        self.stdout.write(self.style.SUCCESS(f'  {len(testimonials)} testimonials created'))
