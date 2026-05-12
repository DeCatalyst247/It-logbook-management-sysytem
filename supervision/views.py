from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from accounts.decorators import supervisor_required
from logbook.models import LogEntry
from django.shortcuts import get_object_or_404, redirect


@supervisor_required
def supervisor_dashboard(request):

    logs = LogEntry.objects.filter(
        student__supervisor=request.user
    ).order_by("-created_at")

    return render(
        request,
        "supervision/supervisor_dashboard.html",
        {"logs": logs}
    )





@supervisor_required
def review_log(request, log_id):

    log = get_object_or_404(
        LogEntry,
        id=log_id,
        student__supervisor=request.user
    )

    if request.method == "POST":
        action = request.POST.get("action")
        comment = request.POST.get("comment")

        log.supervisor_comment = comment

        if action == "approve":
            log.status = "approved"
        else:
            log.status = "rejected"

        log.save()

        return redirect("supervisor_dashboard")

    return render(
        request,
        "supervision/review_log.html",
        {"log": log}
    )