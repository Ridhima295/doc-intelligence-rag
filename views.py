from django.shortcuts import render
from .rag_engine import rag_pipeline

def index(request):
    context = {
        "doc_name": request.session.get("doc_name"),
        "answer": None,
        "sources": [],
        "question": "",
        "status": None,
        "error": None,
    }

    if request.method == "POST":
        if "document" in request.FILES:
            uploaded_file = request.FILES["document"]
            try:
                rag_pipeline.process_document(uploaded_file, uploaded_file.name)
                request.session["doc_name"] = uploaded_file.name
                context["doc_name"] = uploaded_file.name
                context["status"] = f"Successfully indexed '{uploaded_file.name}'!"
            except Exception as e:
                context["error"] = str(e)

        elif "question" in request.POST:
            question = request.POST.get("question", "").strip()
            context["question"] = question
            if question:
                try:
                    answer, sources = rag_pipeline.ask(question)
                    context["answer"] = answer
                    context["sources"] = sources
                except Exception as e:
                    context["error"] = f"Error generating response: {str(e)}"

    return render(request, "rag_app/index.html", context)
