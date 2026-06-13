from django.contrib import admin, messages
from django.contrib.auth.models import Group, Permission
from django.utils import timezone

from .models import Agent, AgentApplication


def ensure_agent_group():
    group, _ = Group.objects.get_or_create(name="Agents")
    permissions = Permission.objects.filter(
        codename__in=[
            "can_add_property",
            "can_edit_property",
            "can_delete_property",
        ]
    )
    group.permissions.set(permissions)
    return group


@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    list_display = ("user",)


@admin.register(AgentApplication)
class AgentApplicationAdmin(admin.ModelAdmin):
    list_display = ("user", "full_name", "phone", "status", "created_at", "reviewed_at")
    list_filter = ("status", "created_at")
    search_fields = ("user__username", "full_name", "phone", "message")
    actions = ["approve_applications", "reject_applications"]

    def approve_applications(self, request, queryset):
        group = ensure_agent_group()

        approved_count = 0
        for application in queryset:
            if application.status == AgentApplication.STATUS_APPROVED:
                continue

            Agent.objects.get_or_create(user=application.user)
            application.user.groups.add(group)

            application.status = AgentApplication.STATUS_APPROVED
            application.reviewed_by = request.user
            application.reviewed_at = timezone.now()
            application.save()

            approved_count += 1

        self.message_user(
            request,
            f"{approved_count} application(s) approved successfully.",
            level=messages.SUCCESS,
        )

    approve_applications.short_description = "Approve selected applications"

    def reject_applications(self, request, queryset):
        updated = queryset.update(
            status=AgentApplication.STATUS_REJECTED,
            reviewed_by=request.user,
            reviewed_at=timezone.now(),
        )
        self.message_user(
            request,
            f"{updated} application(s) rejected.",
            level=messages.WARNING,
        )

    reject_applications.short_description = "Reject selected applications"