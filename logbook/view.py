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