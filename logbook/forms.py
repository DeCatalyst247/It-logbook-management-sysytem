from django import forms
from .models import LogEntry


class LogEntryForm(forms.ModelForm):

    class Meta:
        model = LogEntry
        fields = ["date", "title", "description" , "evidence"
        ]

        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }