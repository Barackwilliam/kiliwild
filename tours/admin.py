from django.contrib import admin
from django.contrib.auth.admin import GroupAdmin as BaseGroupAdmin, UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Group, User
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from unfold.forms import AdminPasswordChangeForm, UserChangeForm, UserCreationForm
from django.utils.html import format_html

from .models import FAQ, Destination, GalleryPhoto, Inclusion, ItineraryDay, Package, PriceTier

admin.site.site_header = "Kili Wild Adventure – Admin"
admin.site.site_title = "Kili Wild Adventure"
admin.site.index_title = "Dashboard"


def thumb(image, size=60):
    if not image:
        return "—"
    return format_html('<img src="{}" alt="" class="kw-thumb" style="width:{}px;height:{}px;min-width:{}px;'
                       'border-radius:8px;object-fit:cover;display:block">', image.url, round(size * 1.4), size, round(size * 1.4))


class PriceTierInline(TabularInline):
    model = PriceTier
    extra = 0
    tab = True
    fields = ("group_size", "price", "is_best", "sort_order")


class ItineraryDayInline(StackedInline):
    model = ItineraryDay
    extra = 0
    tab = True
    fields = (("day_label", "sort_order"), "title", "description", ("elevation", "distance", "hike_time", "habitat"))


class InclusionInline(TabularInline):
    model = Inclusion
    extra = 0
    tab = True
    fields = ("kind", "text", "sort_order")


@admin.register(Package)
class PackageAdmin(ModelAdmin):
    list_display = ("preview", "title", "category", "duration_days", "price_from", "is_featured", "is_active",
                    "sort_order")
    list_display_links = ("preview", "title")
    list_editable = ("price_from", "is_featured", "is_active", "sort_order")
    list_filter = ("category", "is_featured", "is_active")
    search_fields = ("title", "subtitle", "summary")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("destinations",)
    inlines = [PriceTierInline, ItineraryDayInline, InclusionInline]
    readonly_fields = ("preview_large",)
    fieldsets = (
        ("Basics", {"classes": ["tab"], "fields": ("category", "title", "slug", "subtitle", "badge", "duration_days")}),
        ("Short text", {"classes": ["tab"], "fields": ("summary", "why")}),
        ("Full description", {"classes": ["tab"], "fields": ("overview", "highlights")}),
        ("Key facts", {"classes": ["tab"], "fields": ("difficulty", "max_altitude", "accommodation", "best_for", "best_time",
                                  "destinations")}),
        ("Price", {"classes": ["tab"], "fields": ("price_from", "price_note", "tips_note", "extra_notes")}),
        ("Photo", {"classes": ["tab"], "fields": ("image", "preview_large")}),
        ("Display", {"classes": ["tab"], "fields": ("is_featured", "is_active", "sort_order")}),
    )

    @admin.display(description="")
    def preview(self, obj):
        return thumb(obj.image, 44)

    @admin.display(description="Current photo")
    def preview_large(self, obj):
        return thumb(obj.image, 160)


@admin.register(Destination)
class DestinationAdmin(ModelAdmin):
    list_display = ("preview", "name", "kind", "size", "is_active", "sort_order")
    list_display_links = ("preview", "name")
    list_editable = ("is_active", "sort_order")
    list_filter = ("kind",)
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("preview_large",)
    fieldsets = (
        ("Basics", {"classes": ["tab"], "fields": ("name", "slug", "swahili", "kind", "tagline")}),
        ("Text", {"classes": ["tab"], "fields": ("intro", "body", "highlights", "wildlife")}),
        ("Facts", {"classes": ["tab"], "fields": ("size", "known_for", "best_time", "map_key")}),
        ("Photo", {"classes": ["tab"], "fields": ("image", "preview_large")}),
        ("Display", {"classes": ["tab"], "fields": ("is_active", "sort_order")}),
    )

    @admin.display(description="")
    def preview(self, obj):
        return thumb(obj.image, 44)

    @admin.display(description="Current photo")
    def preview_large(self, obj):
        return thumb(obj.image, 160)


@admin.register(FAQ)
class FAQAdmin(ModelAdmin):
    list_display = ("question", "category", "sort_order")
    list_editable = ("sort_order",)
    list_filter = ("category",)
    search_fields = ("question", "answer")


@admin.register(GalleryPhoto)
class GalleryPhotoAdmin(ModelAdmin):
    list_display = ("preview", "caption", "kind", "is_active", "sort_order")
    list_display_links = ("preview",)
    list_editable = ("caption", "kind", "is_active", "sort_order")
    list_filter = ("kind", "is_active")
    search_fields = ("caption",)
    list_per_page = 50

    @admin.display(description="")
    def preview(self, obj):
        return thumb(obj.image)



# Users & groups in the same theme.
admin.site.unregister(User)
admin.site.unregister(Group)


@admin.register(User)
class UserAdmin(BaseUserAdmin, ModelAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm


@admin.register(Group)
class GroupAdmin(BaseGroupAdmin, ModelAdmin):
    pass


def dashboard_callback(request, context):
    """Counts and shortcuts for the admin home page (templates/admin/index.html)."""
    from django.urls import reverse
    url = lambda name: reverse(f"admin:tours_{name}")  # noqa: E731
    no_price = Package.objects.filter(is_active=True, price_from__isnull=True).count()
    context.update({
        "stats": [
            {"label": "Packages", "value": Package.objects.filter(is_active=True).count(), "icon": "landscape",
             "link": url("package_changelist"), "note": f"{no_price} without a price", "warn": no_price > 0},
            {"label": "Destinations", "value": Destination.objects.filter(is_active=True).count(), "icon": "map",
             "link": url("destination_changelist"), "note": "parks, mountains, towns"},
            {"label": "FAQs", "value": FAQ.objects.count(), "icon": "help",
             "link": url("faq_changelist"), "note": "questions on trip pages"},
            {"label": "Gallery photos", "value": GalleryPhoto.objects.filter(is_active=True).count(),
             "icon": "photo_library", "link": url("galleryphoto_changelist"), "note": "shown on /gallery/"},
        ],
        "shortcuts": [
            {"label": "Add a package", "note": "Itinerary, prices, photo", "icon": "add_location_alt",
             "image": "img/slides/kilimanjaro.jpg", "link": url("package_add")},
            {"label": "Edit destinations", "note": "Parks & mountains", "icon": "map",
             "image": "img/slides/crater.jpg", "link": url("destination_changelist")},
            {"label": "Upload photos", "note": "Gallery on /gallery/", "icon": "add_photo_alternate",
             "image": "img/safari.jpg", "link": url("galleryphoto_add")},
            {"label": "Answer FAQs", "note": "Questions guests ask", "icon": "help",
             "image": "img/slides/maasai.jpg", "link": url("faq_changelist")},
        ],
        "recent_tours": Package.objects.order_by("-id")[:6],
        "recent_destinations": Destination.objects.order_by("sort_order", "name")[:6],
    })
    return context
