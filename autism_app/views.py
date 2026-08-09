from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CustomUser, MChatTest, AQTest, ASSQTest, VideoRecord
from .forms import MChatForm, ASSQForm, AQForm
from django.contrib.auth import logout
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from datetime import datetime
from .autism_classifier import process_django_media_video
from django.conf import settings


def analyze_video(request, record_id):
    try:
        video_record = VideoRecord.objects.get(id=record_id)

        # ✅ Get relative path (like: interviews/username/vid.mp4)
        video_relative_path = video_record.video_file.name

        # ✅ Call your classifier
        result = process_django_media_video(video_relative_path, settings.MEDIA_ROOT)

        # ✅ Save the result to the database
        video_record.classification_result = result
        video_record.save()

        return JsonResponse({"status": "success", "result": result})
    
    except VideoRecord.DoesNotExist:
        return JsonResponse({"status": "error", "message": "Video record not found"})

@csrf_exempt
def upload_video(request):
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return JsonResponse({'status': 'unauthorized'}, status=401)

        file = request.FILES.get('video')
        if file:
            try:
                interview = VideoRecord.objects.create(user=request.user, video_file=file)
                return JsonResponse({
                    'status': 'success',
                    'file_url': interview.video_file.url,
                    'record_id': interview.id  # ✅ Added
                })
            except Exception as e:
                return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
        return JsonResponse({'status': 'no_file'}, status=400)
    
    return JsonResponse({'status': 'invalid_method'}, status=405)

# @csrf_exempt
# def upload_video(request):
#     if request.method == 'POST':
#         file = request.FILES.get('video')
#         if file:
#             interview = VideoRecord.objects.create(user=request.user, video_file=file)
#             return JsonResponse({'status': 'success'})
#         return JsonResponse({'status': 'no_file'})
#     return JsonResponse({'status': 'invalid_method'})

def home(request):
    return render(request,'home.html')

def about(request):
    return render(request,'about.html')

@login_required
def profile(request):
    user = request.user  # Fetch the logged-in user's data
    
    if request.method == 'POST':
        # If the form is submitted, update user profile
        user.name = request.POST.get('name')
        user.age = request.POST.get('age')
        user.gender = request.POST.get('gender') or None
        user.height = request.POST.get('height') or None
        user.dob = request.POST.get('dob') or None
        user.location = request.POST.get('location') or None
        user.blood_group = request.POST.get('blood_group') or None

        # If there's a new photo, update it
        if request.FILES.get('photo'):
            user.photo = request.FILES['photo']
        
        user.save()  # Save updated user profile
        
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')  # Redirect to profile page to prevent form resubmission

    context = {
        'user': user,
        'mchat_form': MChatForm(),
        'assq_form': ASSQForm(),
        'aq_form': AQForm(),
    }
    return render(request, 'profile.html', context)

def signup(request):
    if request.method == 'POST':
        name = request.POST['name']
        username = request.POST['username']
        password = request.POST['password']
        height = request.POST['height']
        gender = request.POST['gender']
        age = request.POST['age']
        
        # Check if the username already exists
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup')
        
        # Create a new user object and hash the password
        new_user = CustomUser(name=name, username=username, height=height, gender=gender, age=age)
        new_user.set_password(password)  # Hash the password
        new_user.save()
        
        # Redirect to login page after successful sign-up
        messages.success(request, 'Account created successfully')
        return redirect('login')
    
    return render(request, 'signup.html')


def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)  # securely logs in user and stores session
            return redirect('profile')
        else:
            return render(request, 'login.html', {'error': 'Invalid username or password'})

    return render(request, 'login.html')

def generate_category_counts(test_data, test_name):
    if not test_data:
        return {}

    category_counts = {}

    if test_name == "M-CHAT-R":
        mchat_question_categories = {
            "m_chat_q1": "Social Anxiety",
            "m_chat_q2": "Communication",
            "m_chat_q3": "Communication",
            "m_chat_q4": "Social Anxiety",
            "m_chat_q5": "Sensory Processing",
            "m_chat_q6": "Motor Skills",
            "m_chat_q7": "Communication",
            "m_chat_q8": "Repetitive Behaviour",
            "m_chat_q9": "Social Anxiety",
            "m_chat_q10": "Communication",
            "m_chat_q11": "Social Anxiety",
            "m_chat_q12": "Sensory Processing",
            "m_chat_q13": "Motor Skills",
            "m_chat_q14": "Social Anxiety",
            "m_chat_q15": "Sensory Processing",
            "m_chat_q16": "Communication",
            "m_chat_q17": "Social Anxiety",
            "m_chat_q18": "Communication",
            "m_chat_q19": "Repetitive Behaviour",
            "m_chat_q20": "Social Anxiety",
        }

        risky_questions = test_data.get("risky_questions", [])
        for question in risky_questions:
            category = mchat_question_categories.get(question, "Other")
            category_counts[category] = category_counts.get(category, 0) + 1

    elif test_name == "ASSQ Test":
        assq_question_categories = {
            "assq_q1": "Cognitive Style / Understanding",
            "assq_q2": "Social Interaction",
            "assq_q3": "Cognitive Style / Understanding",
            "assq_q4": "Cognitive Style / Understanding",
            "assq_q5": "Communication",
            "assq_q6": "Communication",
            "assq_q7": "Communication",
            "assq_q8": "Communication",
            "assq_q9": "Sensory and Motor Issues",
            "assq_q10": "Cognitive Style / Understanding",
            "assq_q11": "Communication",
            "assq_q12": "Emotional Understanding",
            "assq_q13": "Communication",
            "assq_q14": "Sensory and Motor Issues",
            "assq_q15": "Social Interaction",
            "assq_q16": "Social Interaction",
            "assq_q17": "Social Interaction",
            "assq_q18": "Cognitive Style / Understanding",
            "assq_q19": "Social Interaction",
            "assq_q20": "Sensory and Motor Issues",
            "assq_q21": "Sensory and Motor Issues",
            "assq_q22": "Repetitive Behavior",
            "assq_q23": "Repetitive Behavior",
            "assq_q24": "Repetitive Behavior",
            "assq_q25": "Social Interaction",
            "assq_q26": "Sensory and Motor Issues",
            "assq_q27": "Sensory and Motor Issues"
        }
        risky_questions = test_data.get("risky_questions", [])
        for question in risky_questions:
            category = assq_question_categories.get(question, "Other")
            category_counts[category] = category_counts.get(category, 0) + 1

    elif test_name == "AQ Test":
        aq_question_categories = {
            "aq_q1": "Social Skills",
            "aq_q2": "Attention Switching",
            "aq_q3": "Imagination",
            "aq_q4": "Attention Switching",
            "aq_q5": "Attention to Detail",
            "aq_q6": "Attention to Detail",
            "aq_q7": "Communication",
            "aq_q8": "Imagination",
            "aq_q9": "Other",  # Optional / placeholder
            "aq_q10": "Social Skills",
            "aq_q11": "Social Skills",
            "aq_q12": "Attention to Detail",
            "aq_q13": "Communication",
            "aq_q14": "Imagination",
            "aq_q15": "Communication",
            "aq_q16": "Attention Switching",
            "aq_q17": "Social Skills",
            "aq_q18": "Communication",
            "aq_q19": "Attention to Detail",
            "aq_q20": "Imagination",
            "aq_q21": "Imagination",
            "aq_q22": "Social Skills",
            "aq_q23": "Attention to Detail",
            "aq_q24": "Imagination",
            "aq_q25": "Attention Switching",
            "aq_q26": "Social Skills",
            "aq_q27": "Communication",
            "aq_q28": "Attention Switching",
            "aq_q29": "Attention to Detail",
            "aq_q30": "Attention to Detail",
            "aq_q31": "Social Skills",
            "aq_q32": "Communication",
            "aq_q33": "Social Skills",
            "aq_q34": "Attention Switching",
            "aq_q35": "Communication",
            "aq_q36": "Imagination",
            "aq_q37": "Attention Switching",
            "aq_q38": "Social Skills",
            "aq_q39": "Communication",
            "aq_q40": "Imagination",
            "aq_q41": "Attention to Detail",
            "aq_q42": "Imagination",
            "aq_q43": "Attention Switching",
            "aq_q44": "Social Skills",
            "aq_q45": "Communication",
            "aq_q46": "Attention Switching",
            "aq_q47": "Social Skills",
            "aq_q48": "Communication",
            "aq_q49": "Attention to Detail",
            "aq_q50": "Imagination"
        }
        risky_questions = test_data.get("risky_questions", [])
        for question in risky_questions:  # e.g., ['aq_q3', 'aq_q14', 'aq_q27']
            category = aq_question_categories.get(question, "Other")
            category_counts[category] = category_counts.get(category, 0) + 1

    return category_counts

@login_required
def dashboard(request):
    user = request.user

    # Fetch all results
    mchat_tests = MChatTest.objects.filter(user=user).values('date_taken', 'score', 'risky_questions')
    aq_tests = AQTest.objects.filter(user=user).values('date_taken', 'score', 'risky_questions')
    assq_tests = ASSQTest.objects.filter(user=user).values('date_taken', 'score', 'risky_questions')

    def parse_date(date_obj):
        if isinstance(date_obj, str):
            try:
                return datetime.strptime(date_obj, "%Y-%m-%d %H:%M:%S")
            except ValueError:
                return datetime.strptime(date_obj, "%Y-%m-%d")
        return date_obj

    latest_test_name = ""
    latest_test_data = None
    latest_date = None
    test_results = []

    # M-CHAT
    for test in mchat_tests:
        score = test['score']
        test_date = parse_date(test['date_taken'])

        if score >= 8:
            risk = "High Risk"
        elif score > 3:
            risk = "Medium Risk"
        else:
            risk = "Low Risk"

        test_results.append({
            'date': test['date_taken'],
            'test_name': 'M-CHAT-R',
            'score': score,
            'risk_level': risk,
        })

        if latest_date is None or test_date > latest_date:
            latest_date = test_date
            latest_test_name = "M-CHAT-R"
            latest_test_data = test

    # AQ
    for test in aq_tests:
        score = test['score']
        test_date = parse_date(test['date_taken'])

        if score >= 32:
            risk = "High Risk"
        elif score >= 26:
            risk = "Medium Risk"
        else:
            risk = "Low Risk"

        test_results.append({
            'date': test['date_taken'],
            'test_name': 'AQ Test',
            'score': score,
            'risk_level': risk,
        })

        if latest_date is None or test_date > latest_date:
            latest_date = test_date
            latest_test_name = "AQ Test"
            latest_test_data = test

    # ASSQ
    for test in assq_tests:
        score = test['score']
        test_date = parse_date(test['date_taken'])

        if score >= 22:
            risk = "High Risk"
        elif score >= 15:
            risk = "Medium Risk"
        else:
            risk = "Low Risk"

        test_results.append({
            'date': test['date_taken'],
            'test_name': 'ASSQ Test',
            'score': score,
            'risk_level': risk,
        })

        if latest_date is None or test_date > latest_date:
            latest_date = test_date
            latest_test_name = "ASSQ Test"
            latest_test_data = test

    # ✅ Now generate category counts based only on latest test
    category_counts = generate_category_counts(latest_test_data, latest_test_name)

    # Sort test results by most recent
    test_results = sorted(test_results, key=lambda x: parse_date(x['date']), reverse=True)

    context = {
        'user': user,
        'test_results': test_results,
        'category_counts': category_counts,
        'latest_test_name': latest_test_name,
        'latest_test_data': latest_test_data,
    }
    return render(request, 'Dashboard.html', context)


def home2(request):
    return render(request, '_Home.html')

def about2(request):
    return render(request, '_About.html')


def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def submit_mchat(request):
    if request.method == 'POST':
        form = MChatForm(request.POST)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.user = request.user
            instance.calculate_score()
            instance.save()
            messages.success(request, 'M-CHAT test submitted successfully! Check the results on the dashboard')
            return redirect('profile')
    messages.error(request, "There was an error submitting the M-CHAT Test.")
    return redirect('profile')

@login_required
def submit_aq(request):
    if request.method == 'POST':
        form = AQForm(request.POST)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.user = request.user
            instance.calculate_score()
            instance.save()
            messages.success(request, 'AQ Test submitted successfully! Check the results on the dashboard')
            return redirect('profile')
    messages.error(request, "There was an error submitting the AQ Test.")
    return redirect('profile')

@login_required
def submit_assq(request):
    if request.method == 'POST':
        form = ASSQForm(request.POST)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.user = request.user
            instance.calculate_score()
            instance.save()
            messages.success(request, 'ASSQ Test submitted successfully! Check the results on the dashboard')
            return redirect('profile')
    messages.error(request, "There was an error submitting the ASSQ Test.")
    return redirect('profile')


