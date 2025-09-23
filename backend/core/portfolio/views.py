from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
import functools  # For partials (higher-order funcs)
from datetime import datetime  # For logging current time

# Lambda: Anonymous function for quick, one-off ops (e.g., filtering)
greet = lambda name: f"Hello, {name}!"  # Concise alternative to def greet(name): return f"Hello, {name}!"

# *args, **kwargs: Flexible args – * for positional (tuple), ** for keyword (dict)
def flexible_handler(*args, **kwargs):
    # Example: args = (req, view_func); kwargs = {'user_id': 1}
    user_id = kwargs.get('user_id', 1)
    return JsonResponse({'message': f"Args: {args}, Kwargs user: {user_id}"})

# Decorator: Wrapper func modifying behavior (e.g., logging)
def log_view(view_func):
    @functools.wraps(view_func)  # Preserves metadata
    def wrapper(request, *args, **kwargs):
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f"Request to {request.path} at {now}")
        return view_func(request, *args, **kwargs)
    return wrapper

@require_http_methods(["GET"])  # Django decorator: Restrict methods
@log_view
def home(request):
    message = greet("Developer")  # Lambda call
    return JsonResponse({'welcome': message, 'python_power': 'Args/lambdas make code flexible!'})