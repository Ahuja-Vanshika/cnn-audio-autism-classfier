from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin


class CustomUserManager(BaseUserManager):
    def create_user(self, username, password=None, **extra_fields):
        if not username:
            raise ValueError('The Username must be set')
        user = self.model(username=username, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(username, password, **extra_fields)


class CustomUser(AbstractBaseUser, PermissionsMixin):
    name = models.CharField(max_length=50)
    username = models.CharField(max_length=20, unique=True)
    password = models.CharField(max_length=128)
    height = models.IntegerField(blank=True, null=True)
    gender = models.CharField(max_length=10, blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    photo = models.ImageField(upload_to='user_photo/', blank=True, null=True)
    dob = models.DateField(null=True, blank=True)
    location = models.CharField(max_length=100, null=True, blank=True)
    blood_group = models.CharField(max_length=5, null=True, blank=True)


    # Required for custom user models
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['name', 'height', 'gender', 'age']  # Add any additional required fields here

    objects = CustomUserManager()

    def __str__(self):
        return self.username

class MChatTest(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    date_taken = models.DateTimeField(auto_now_add=True)
    m_chat_q1 = models.CharField(max_length=30)
    m_chat_q2 = models.CharField(max_length=30)
    m_chat_q3 = models.CharField(max_length=30)
    m_chat_q4 = models.CharField(max_length=30)
    m_chat_q5 = models.CharField(max_length=30)
    m_chat_q6 = models.CharField(max_length=30)
    m_chat_q7 = models.CharField(max_length=30)
    m_chat_q8 = models.CharField(max_length=30)
    m_chat_q9 = models.CharField(max_length=30)
    m_chat_q10 = models.CharField(max_length=30)
    m_chat_q11 = models.CharField(max_length=30)
    m_chat_q12 = models.CharField(max_length=30)
    m_chat_q13 = models.CharField(max_length=30)
    m_chat_q14 = models.CharField(max_length=30)
    m_chat_q15 = models.CharField(max_length=30)
    m_chat_q16 = models.CharField(max_length=30)
    m_chat_q17 = models.CharField(max_length=30)
    m_chat_q18 = models.CharField(max_length=30)
    m_chat_q19 = models.CharField(max_length=30)
    m_chat_q20 = models.CharField(max_length=30)
    score = models.IntegerField(default=0)
    risky_questions = models.JSONField(default=list, blank=True)

    def calculate_score(self):
        score = 0
        scored_questions = []                   # storing the field names of he questions that contribute to the score
        special_yes_questions = ['m_chat_q2', 'm_chat_q5', 'm_chat_q12']

        for i in range(1, 21):  # Questions 1 to 20
            field_name = f"m_chat_q{i}"
            answer = getattr(self, field_name)

            if field_name in special_yes_questions and answer == 'yes':
                score += 1
                scored_questions.append(field_name)
            elif field_name not in special_yes_questions and answer == 'no':
                score += 1
                scored_questions.append(field_name)

        self.score = score
        self.risky_questions = scored_questions
        self.save()

   
class AQTest(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    date_taken = models.DateTimeField(auto_now_add=True)
    aq_q1 = models.CharField(max_length=30)
    aq_q2 = models.CharField(max_length=30)
    aq_q3 = models.CharField(max_length=30)
    aq_q4 = models.CharField(max_length=30)
    aq_q5 = models.CharField(max_length=30)
    aq_q6 = models.CharField(max_length=30)
    aq_q7 = models.CharField(max_length=30)
    aq_q8 = models.CharField(max_length=30)
    aq_q9 = models.CharField(max_length=30)
    aq_q10 = models.CharField(max_length=30)
    aq_q11 = models.CharField(max_length=30)
    aq_q12 = models.CharField(max_length=30)
    aq_q13 = models.CharField(max_length=30)
    aq_q14 = models.CharField(max_length=30)
    aq_q15 = models.CharField(max_length=30)
    aq_q16 = models.CharField(max_length=30)
    aq_q17 = models.CharField(max_length=30)
    aq_q18 = models.CharField(max_length=30)
    aq_q19 = models.CharField(max_length=30)
    aq_q20 = models.CharField(max_length=30)
    aq_q21 = models.CharField(max_length=30)
    aq_q22 = models.CharField(max_length=30)
    aq_q23 = models.CharField(max_length=30)
    aq_q24 = models.CharField(max_length=30)
    aq_q25 = models.CharField(max_length=30)
    aq_q26 = models.CharField(max_length=30)
    aq_q27 = models.CharField(max_length=30)
    aq_q28 = models.CharField(max_length=30)
    aq_q29 = models.CharField(max_length=30)
    aq_q30 = models.CharField(max_length=30)
    aq_q31 = models.CharField(max_length=30)
    aq_q32 = models.CharField(max_length=30)
    aq_q33 = models.CharField(max_length=30)
    aq_q34 = models.CharField(max_length=30)
    aq_q35 = models.CharField(max_length=30)
    aq_q36 = models.CharField(max_length=30)
    aq_q37 = models.CharField(max_length=30)
    aq_q38 = models.CharField(max_length=30)
    aq_q39 = models.CharField(max_length=30)
    aq_q40 = models.CharField(max_length=30)
    aq_q41 = models.CharField(max_length=30)
    aq_q42 = models.CharField(max_length=30)
    aq_q43 = models.CharField(max_length=30)
    aq_q44 = models.CharField(max_length=30)
    aq_q45 = models.CharField(max_length=30)
    aq_q46 = models.CharField(max_length=30)
    aq_q47 = models.CharField(max_length=30)
    aq_q48 = models.CharField(max_length=30)
    aq_q49 = models.CharField(max_length=30)
    aq_q50 = models.CharField(max_length=30)
    score = models.IntegerField(default=0)
    risky_questions = models.JSONField(default=list, blank=True)

    def calculate_score(self):
        score = 0
        # Questions where "Disagree" means autistic trait
        scored_questions = []
        disagree_questions = [
        'aq_q1', 'aq_q3', 'aq_q8', 'aq_q10', 'aq_q11', 'aq_q12', 'aq_q14',
        'aq_q15', 'aq_q17', 'aq_q24', 'aq_q25', 'aq_q27', 'aq_q28', 'aq_q29', 
        'aq_q30', 'aq_q31', 'aq_q32', 'aq_q34', 'aq_q36', 'aq_q37', 'aq_q38', 
        'aq_q40', 'aq_q44', 'aq_q48', 'aq_q49', 'aq_q50'
        ]

        for i in range(1, 51):
            field_name = f"aq_q{i}"
            answer = getattr(self, field_name)

            if field_name in disagree_questions:
                if answer in ['slightly_disagree', 'definitely_disagree']:
                    score += 1
                    scored_questions.append(field_name)
            else:
                if answer in ['slightly_agree', 'definitely_agree']:
                    score += 1
                    scored_questions.append(field_name)

        self.score = score
        self.risky_questions = scored_questions
        self.save()


class ASSQTest(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    date_taken = models.DateTimeField(auto_now_add=True)
    assq_q1 = models.CharField(max_length=30)
    assq_q2 = models.CharField(max_length=30)
    assq_q3 = models.CharField(max_length=30)
    assq_q4 = models.CharField(max_length=30)
    assq_q5 = models.CharField(max_length=30)
    assq_q6 = models.CharField(max_length=30)
    assq_q7 = models.CharField(max_length=30)
    assq_q8 = models.CharField(max_length=30)
    assq_q9 = models.CharField(max_length=30)
    assq_q10 = models.CharField(max_length=30)
    assq_q11 = models.CharField(max_length=30)
    assq_q12 = models.CharField(max_length=30)
    assq_q13 = models.CharField(max_length=30)
    assq_q14 = models.CharField(max_length=30)
    assq_q15 = models.CharField(max_length=30)
    assq_q16 = models.CharField(max_length=30)
    assq_q17 = models.CharField(max_length=30)
    assq_q18 = models.CharField(max_length=30)
    assq_q19 = models.CharField(max_length=30)
    assq_q20 = models.CharField(max_length=30)
    assq_q21 = models.CharField(max_length=30)
    assq_q22 = models.CharField(max_length=30)
    assq_q23 = models.CharField(max_length=30)
    assq_q24 = models.CharField(max_length=30)
    assq_q25 = models.CharField(max_length=30)
    assq_q26 = models.CharField(max_length=30)
    assq_q27 = models.CharField(max_length=30)
    score = models.IntegerField(default=0)
    risky_questions = models.JSONField(default=list, blank=True)

    def calculate_score(self):
        score = 0
        scored_questions = []
        choice_to_score = {'no':0, 'somewhat':1, 'yes':2}

        for i in range(1, 28):
            field_name = f"assq_q{i}"
            choice = getattr(self, field_name).lower()
            value = choice_to_score.get(choice, 0)
            score += value
            if value in [1, 2]:
                scored_questions.append(field_name)


        self.score = score
        self.risky_questions = scored_questions
        self.save()

def user_directory_path(instance, filename):
    ext = filename.split('.')[-1]
    filename = f"{instance.user.username}_interview.{ext}"
    return f'interviews/{instance.user.username}/{filename}'

class VideoRecord(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    video_file = models.FileField(upload_to=user_directory_path)
    date_recorded = models.DateTimeField(auto_now_add=True)
    classification_result = models.CharField(max_length=20, null=True, blank=True)
