from langchain_core.tools import tool
from langchain_core.runnables import RunnableConfig
from documents.models import Document

@tool
def list_documents(config: RunnableConfig):
    """
    Get the laset 5 documents for the current user
    """

    configurable = config.get('configurable') or config.get('metadata')
    user_id = configurable.get('user_id')
    qs = Document.objects.filter(owner_id= user_id, active=True).order_by("-created_at")
    response=[]
    limit=5
    for doc in qs[:limit]:
        response.append(
            {
                "id": doc.id,
                "title": doc.title
            }
        )
    return response


@tool
def get_document(doc_id: int, config: RunnableConfig):
    """
    Get document by id
    """
    configurable = config.get('configurable') or config.get('metadata')
    user_id = configurable.get('user_id')
    if(user_id is None):
        raise Exception('User id is required')
    try:
        doc = Document.objects.get(id=doc_id, owner_id=user_id, active=True)
    except Document.DoesNotExist:
        raise Exception('Document does not exist')
    except :
        raise Exception('Invalid request for document details, try again.')
    response = {
        "id": doc.id,
        "title": doc.title,
        "content": doc.content,
        "created_at": doc.created_at,
    }
    return response

@tool
def create_document(title: str, content: str, config: RunnableConfig):
    """
    Create a new document to store for the user

    Arguments are :
    -:title: string max characters of 100
    -:content: a long format text in many paragraphs or pages
    """
    configurable = config.get('configurable') or config.get('metadata')
    user_id = configurable.get('user_id')
    if(user_id is None):
        raise Exception('User id is required')
    doc = Document.objects.create(title=title, content=content, owner_id=user_id, active=True)
    response ={
        "id": doc.id,
        "title": doc.title,
        "content": doc.content,
        "created_at": doc.created_at,
    }
    return response


@tool
def update_document(doc_id: int,  config: RunnableConfig, title: str =None, content: str=None):
    """
    Update an existing document for the current user

    Arguments are :
    -:doc_id: id of document to update
    -:title: string max characters of 100
    -:content: a long format text in many paragraphs or pages
    """
    configurable = config.get('configurable') or config.get('metadata')
    user_id = configurable.get('user_id')
    if(user_id is None):
        raise Exception('User id is required')
    try:
        doc = Document.objects.get(id=doc_id, owner_id=user_id, active=True)
    except Document.DoesNotExist:
        raise Exception('Document does not exist')
    except :
        raise Exception('Invalid request for document details, try again.')
    if title is not None:
        doc.title = title
    if content is not None:
        doc.content = content
    # doc = Document.objects.update(title=title, content=content, owner_id=user_id, active=True)
    if title or content:
        doc.save()

    response ={
        "id": doc.id,
        "title": doc.title,
        "content": doc.content,
        "created_at": doc.created_at,
    }
    return response



@tool
def delete_document(doc_id: int, config: RunnableConfig):
    """
    Delete the document for the current user by doc-id
    """
    configurable = config.get('configurable') or config.get('metadata')
    user_id = configurable.get('user_id')
    if(user_id is None):
        raise Exception('User id is required')
    try:
        doc = Document.objects.get(id=doc_id, owner_id=user_id, active=True)
    except Document.DoesNotExist:
        raise Exception('Document does not exist')
    except :
        raise Exception('Invalid request for document details, try again.')
    doc.delete()
    response = {
        "message": "Document deleted successfully"
    }
    return response



document_tools=[get_document, list_documents, create_document, update_document, delete_document]