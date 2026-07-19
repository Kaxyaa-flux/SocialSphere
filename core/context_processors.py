def global_context(request):
    """
    Add global context variables available to all templates.
    """
    return {
        'app_name': 'SocialSphere',
    }
