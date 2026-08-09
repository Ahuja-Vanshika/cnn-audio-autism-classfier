from django import forms
from .models import MChatTest, ASSQTest, AQTest

class MChatForm(forms.ModelForm):
    YES_NO = [('yes', 'Yes'), ('no', 'No')]
    
    m_chat_q1 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="1. If you point at something across the room, does your child look at it? (FOR EXAMPLE, if you point at a toy or an animal, does your child look at the toy or animal?)")
    m_chat_q2 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="2. Have you ever wondered if your child might be deaf?")
    m_chat_q3 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="3. Does your child play pretend or make-believe? (FOR EXAMPLE, pretend to talk on a phone, or pretend to feed a doll or stuffed animal?)")
    m_chat_q4 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="4. Does your child like climbing on things? (FOR EXAMPLE, furniture, playground equipment, or stairs)")
    m_chat_q5 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="5. Does your child make unusual finger movements near his or her eyes? (FOR EXAMPLE, does your child wiggle his or her fingers close to his or her eyes?)")
    m_chat_q6 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="6. Does your child point with one finger to ask for something or to get help? (FOR EXAMPLE, pointing to a snack or toy that is out of reach)")
    m_chat_q7 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="7. Does your child point with one finger to show you something interesting? (FOR EXAMPLE, pointing to an airplane in the sky or a big truck/car in the road)")
    m_chat_q8 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="8. Is your child interested in other children? (FOR EXAMPLE, does your child watch other children, smile at them, or go to them?)")
    m_chat_q9 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="9. Does your child show you things by bringing them to you or holding them up for you to see and not to get help, but just to share? (FOR EXAMPLE, showing you a flower, a stuffed animal, or a toy truck) ")
    m_chat_q10 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="10. Does your child respond when you call his or her name? (FOR EXAMPLE, does he or she look up, talk or babble, or stop what he or she is doing when you call his or her name?")
    m_chat_q11 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="11. When you smile at your child, does he or she smile back at you?")
    m_chat_q12 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="12. Does your child get upset by everyday noises? (FOR EXAMPLE, does your child scream or cry to noise such as a vacuum cleaner or loud music?)")
    m_chat_q13 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="13. Does your child walk?")
    m_chat_q14 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="14. Does your child look you in the eye when you are talking to him or her, playing with him or her, or dressing him or her?")
    m_chat_q15 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="15. Does your child try to copy what you do? (FOR EXAMPLE, wave bye-bye, clap, or make a funny noise when you do)")
    m_chat_q16 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="16. If you turn your head to look at something, does your child look around to see what you are looking at?")
    m_chat_q17 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="17. Does your child try to get you to watch him or her? (FOR EXAMPLE, does your child look at you for praise, or say “look” or “watch me”?)")
    m_chat_q18 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="18. Does your child understand when you tell him or her to do something? (FOR EXAMPLE, if you do not point, can your child understand “put the book on the chair” or “bring me the blanket”?)")
    m_chat_q19 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="19. If something new happens, does your child look at your face to see how you feel about it? (FOR EXAMPLE, if he or she hears a strange or funny noise, or sees a new toy, will he or she look at your face?)")
    m_chat_q20 = forms.ChoiceField(choices=YES_NO, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="20. Does your child like movement activities? (FOR EXAMPLE, being swung or bounced on your knee)")
    
    class Meta:
        model = MChatTest
        fields = ['m_chat_q1', 'm_chat_q2', 'm_chat_q3', 'm_chat_q4', 'm_chat_q5', 'm_chat_q6', 'm_chat_q7', 'm_chat_q8', 'm_chat_q9', 'm_chat_q10', 'm_chat_q11', 'm_chat_q12',
                   'm_chat_q13', 'm_chat_q14', 'm_chat_q15', 'm_chat_q16', 'm_chat_q17', 'm_chat_q18', 'm_chat_q19', 'm_chat_q20']

class ASSQForm(forms.ModelForm):
    THREE_OPTIONS = [('no', 'No'), ('somewhat', 'Somewhat'), ('yes', 'Yes')]
    
    assq_q1 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="1. is old-fashioned or precocious")
    assq_q2 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="2. is regarded as an 'eccentricprofessor' by the other children")
    assq_q3 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="3. lives somewhat in a world of his/her own with restricted idiosyncratic intellectual interests")
    assq_q4 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="4. accumulates facts on certain subjects (good rote memory) but does not really understand the meaning")
    assq_q5 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="5. has a literal understanding of ambiguous and metaphorical language")
    assq_q6 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="6. has a deviant style of communication with a formal, fussy, old-fashioned or “robot-like” language")
    assq_q7 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="7. invents idiosyncratic words and expressions")
    assq_q8 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="8. has a different voice or speech")
    assq_q9 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="9. expresses sounds involuntarily; clears throat, grunts, smacks, cries or screams")
    assq_q10 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="10. is surprisingly good at some things and surprisingly poor at others")
    assq_q11 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="11. uses language freely but fails to make adjustment to fit social contexts or the needs of different listeners")
    assq_q12 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="12. lacks empathy")
    assq_q13 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="13. makes naive and embarrassing remarks")
    assq_q14 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="14. has a deviant style of gaze")
    assq_q15 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="15. wishes to be sociable but fails to make relationships with peers")
    assq_q16 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="16. can be with other children but only on his/her terms")
    assq_q17 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="17. lacks best friend")
    assq_q18 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="18. lacks common sense")
    assq_q19 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="19. is poor at games: no idea of cooperating in a team, scores “own goals”")
    assq_q20 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="20. has clumsy, ill coordinated, ungainly, awkward movements or gestures")
    assq_q21 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="21. has involuntary face or body movements")
    assq_q22 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="22. has difficulties in completing simple daily activities because of compulsory repetition of certain actions or thoughts")
    assq_q23 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="23. has special routines: insists on no change")
    assq_q24 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="24. shows idiosyncratic attachment to objects")
    assq_q25 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="25. is bullied by other children")
    assq_q26 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="26. has markedly unusual facial expression")
    assq_q27 = forms.ChoiceField(choices=THREE_OPTIONS, widget=forms.RadioSelect(attrs={'class': 'radio-horizontal'}), label="27. has markedly unusual posture")
    
    class Meta:
        model = ASSQTest
        fields = ['assq_q1', 'assq_q2', 'assq_q3', 'assq_q4', 'assq_q5', 'assq_q6', 'assq_q7', 'assq_q8', 'assq_q9', 'assq_q10', 'assq_q11', 'assq_q12', 'assq_q13', 'assq_q14',
                  'assq_q15', 'assq_q16', 'assq_q17', 'assq_q18', 'assq_q19', 'assq_q20', 'assq_q21', 'assq_q22', 'assq_q23', 'assq_q24', 'assq_q25', 'assq_q26', 'assq_q27']

class AQForm(forms.ModelForm):
    OPTIONS = [
        ('definitely_agree', 'Definitely Agree'), ('slightly_agree', 'Slightly Agree'), ('slightly_disagree', 'Slightly Disagree'), ('definitely_disagree', 'Definitely Disagree')
    ]
    
    aq_q1 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="1. I prefer to do things with others rather than on my own.")
    aq_q2 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="2. I prefer to do things the same way over and over again.")
    aq_q3 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="3. If I try to imagine something, I find it very easy to create a picture in my mind")
    aq_q4 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="4. I frequently get so strongly absorbed in one thing that I lose sight of other things.")
    aq_q5 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="5. I often notice small sounds when other do not.")
    aq_q6 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="6. I usually notice car number plates or similar strings of information.")
    aq_q7 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="7. Other people frequently tell me that what I've said is impolite, even though I think it is polite.")
    aq_q8 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="8. When I'm reading a story, I can easily imagine what the characters might look like.")
    aq_q9 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="9. I am fascinated by dates.")
    aq_q10 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="10. In a scoial group, I can easily keep track of several different people's conversations.")
    aq_q11 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="11. I find social situations easy.")
    aq_q12 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="12. I tend to notice details that others do not.")
    aq_q13 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="13. I would rather go to a library than to a party.")
    aq_q14 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="14. I find making up stories easy.")
    aq_q15 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="15. I find myself drawn more strongly to people than to things.")
    aq_q16 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="16. I tend to have a very strong interests, which I get upset about if I can't pursue.")
    aq_q17 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="17. I enjoy social chichat.")
    aq_q18 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="18. When I talk, it isn't always easy for others to get a word in edgewise.")
    aq_q19 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="19. I am fascinated by numbers.")
    aq_q20 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="20. When I'm reading a story, I find it difficult to work out the characters' intentions.")
    aq_q21 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="21. I don't particularly enjoy reading fiction.")
    aq_q22 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="22. I find it hard to make new friends.")
    aq_q23 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="23. I notice patterns in things all the time.")
    aq_q24 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="24. I would rather go to the theatre than to a museum.")
    aq_q25 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="25. It does not upset me if my daily routine is disturbed.")
    aq_q26 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="26. I frequently find that I don't know how to keep a conversation.")
    aq_q27 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="27. I find it easy to 'read between the lines' when someone is talking to me.")
    aq_q28 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="28. I usually concentrate more on the whole picture, rather than on the small details.")
    aq_q29 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="29. I am not very good at remembering phone numbers.")
    aq_q30 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="30. I don't usually notice small changes in a situation or a person's appearance.")
    aq_q31 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="31. I know how to tell if someone listening to me is getting bored.")
    aq_q32 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="32. I find it easy to do more than one thing at once.")
    aq_q33 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="33. When I talk on the phone, I'm not sure when it's my turn to speak.")
    aq_q34 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="34. I enjoy doing things spontaneously.")
    aq_q35 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="35. I am often the last to understand the point of a joke.")
    aq_q36 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="36. I find it easy to work out what someone is thinking or feeling just by looking at their face.")
    aq_q37 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="37. If there is an interruption, I can switch back to what I was doing very quickly.")
    aq_q38 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="38. I am good at social chitchat.")
    aq_q39 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="39. People often tell me that I keep going on and on about the same thing.")
    aq_q40 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="40. When I was young, I used to enjoy playing games involving pretending with other children.")
    aq_q41 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="41. I like to collect information about categories of things (e.g., types of cars, birds, trains, plants)")
    aq_q42 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="42. I find it difficult to imagine what it would be like to be someone else.")
    aq_q43 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="43. I like to carefully plan any activities I participate in.")
    aq_q44 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="44. i enjoy social occasion.")
    aq_q45 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="45. I find it difficult to work out people's intentions.")
    aq_q46 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="46. New situations make me anxious.")
    aq_q47 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="47. I enjoy meeting new people.")
    aq_q48 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="48. I am a good diplomat.")
    aq_q49 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="49. I am not very good at remembering people's date of birth.")
    aq_q50 = forms.ChoiceField(choices=OPTIONS, widget=forms.RadioSelect, label="50. I find it very easy to play games with children that involve pretending.")
 
 
    class Meta:
        model = AQTest
        fields = ['aq_q1', 'aq_q2', 'aq_q3', 'aq_q4', 'aq_q5', 'aq_q6', 'aq_q7', 'aq_q8', 'aq_q9', 'aq_q10', 'aq_q11', 'aq_q12','aq_q13', 'aq_q14','aq_q15', 'aq_q16',
                  'aq_q17', 'aq_q18', 'aq_q19', 'aq_q20', 'aq_q21', 'aq_q22', 'aq_q23', 'aq_q24','aq_q25', 'aq_q26','aq_q27', 'aq_q28','aq_q29', 'aq_q30','aq_q31', 'aq_q32','aq_q33', 'aq_q34',
                   'aq_q35', 'aq_q36', 'aq_q37', 'aq_q38', 'aq_q39', 'aq_q40', 'aq_q41', 'aq_q42', 'aq_q43', 'aq_q44', 'aq_q45', 'aq_q46', 'aq_q47', 'aq_q48', 'aq_q49', 'aq_q50']
