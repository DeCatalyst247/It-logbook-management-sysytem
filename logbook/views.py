# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.decorators import student_required

from .models import LogEntry
from .forms import LogEntryForm


@student_required
def create_log(request):

    form = LogEntryForm(
        request.POST or None,
        request.FILES or None
    )

    if form.is_valid():

        log = form.save(commit=False)
        log.student = request.user

        # ⭐️ Duplicate protection
        existing_log = LogEntry.objects.filter(
            student=request.user,
            date=log.date
        ).exists()

        if existing_log:
            messages.error(
                request,
                "You already submitted a log for this date."
            )
        else:
            log.save()
            messages.success(request, "Log submitted successfully.")
            return redirect("log_list")

    return render(
        request,
        "logbook/create_log.html",
        {"form": form}
    )



@student_required
def log_list(request):

    logs = LogEntry.objects.filter(
        student=request.user
    )

    return render(
        request,
        "logbook/log_list.html",
        {"logs": logs}
    )

@student_required
def delete_log(request, pk):

    log = get_object_or_404(
        LogEntry,
        pk=pk,
        student=request.user
    )

    if request.method == "POST":
        log.delete()
        messages.success(request, "Log deleted.")
        return redirect("log_list")

    return render(
        request,
        "logbook/log_delete.html",
        {"log": log}
    )



@student_required
def update_log(request, pk):

    log = get_object_or_404(
        LogEntry,
        pk=pk,
        student=request.user
    )

    form = LogEntryForm(
        request.POST or None,
        instance=log
    )

    if form.is_valid():
        form.save()
        messages.success(request, "Log updated.")
        return redirect("log_list")

    return render(
        request,
        "logbook/log_update.html",
        {"form": form}
    )