from django import forms
from . models import Registration
from django.core.validators import RegexValidator, EmailValidator
from django.core.exceptions import ValidationError
import re

# DEFINE SELECTIONS TO THE FORM
TIME = (
    ('Morning','Morning'),
    ('Evening','Evening'),
    ('Fulltime','Fulltime'),
)

ACCOMODATION = (
    ('off campus','off campus'),
    ('on campus','on campus'),
    ('both','both'),
)

CERTIFICATE = (
    ('secondary education', 'secondary education'),
    ('high level', 'high level'),
    ('basic technical certificate', 'basic technical certificate'),
    ('diploma', 'diploma'),
)

DISABILITY = (
    ('vision Impairment', 'vision Impairment'),
    ('deaf or hard of hearing', 'deaf or hard of hearing'),
    ('mental health conditions', 'mental health conditions'),
    ('intellectual disability', 'intellectual disability'),
    ('acquired brain injury', 'acquired brain injury'),
    ('autism spectrum disorder', 'autism spectrum disorder'),
    ('physical disability', 'physical disability'),
    ('none', 'none'),
)

MARITAL = (
    ('married', 'married'),
    ('single', 'single'),
)

REGION = (
    ('Default', 'Tanzania'),
    ('Dodoma', 'Dodoma'),
    ('Tanga', 'Tanga'),
    ('Arusha','Arusha'),
    ('Tabora', 'Tabora'),
    ('Mwanza', 'Mwanza'),
    ('Kigoma', 'Kigoma'),
    ('Kilimanjaro', 'Kilimanjaro'),
    ('Pwani', 'Pwani'),
    ('Morogoro', 'Morogoro'),
    ('Singida', 'Singida'),
    ('Shinyanga', 'Shinyanga'),
    ('Zanzibar', 'Zanzibar')
)

# Functions for lower case 
class Lowercase(forms.CharField):
    def to_python(self, value):
        if value:
            return value.lower()
        return value


class DataForm(forms.ModelForm):
    
    # Validate data for the first name
    firstname = forms.CharField(
        label='First name',
        min_length=2,
        max_length=50,
        validators=[RegexValidator(
            r'^[a-zA-ZÀ-ÿ\s]*$',
            message="Only letters are allowed"
        )],
        error_messages={
            'required': 'First name is required',
            'min_length': 'First name must be at least 2 characters',
            'max_length': 'First name cannot exceed 50 characters'
        },
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Your first name',
            'class': 'form-control',
            'style': 'text-transform:capitalize'
        })
    )
    
    # Validate data for the last name
    lastname = forms.CharField(
        label='Last name',
        min_length=2,
        max_length=50,
        validators=[RegexValidator(
            r'^[a-zA-ZÀ-ÿ\s]*$',
            message="Only letters are allowed"
        )],
        error_messages={
            'required': 'Last name is required',
            'min_length': 'Last name must be at least 2 characters',
            'max_length': 'Last name cannot exceed 50 characters'
        },
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Your last name',
            'class': 'form-control',
            'style': 'text-transform:capitalize'
        })
    )
    
    # Validate data for the email
    email = forms.EmailField(
        label='Email address',
        max_length=254,
        required=True,
        validators=[
            EmailValidator(message='Please enter a valid email address')
        ],
        error_messages={
            'required': 'Email address is required',
            'invalid': 'Please enter a valid email address (e.g., name@example.com)'
        },
        widget=forms.EmailInput(attrs={
            'placeholder': 'name@example.com',
            'autocomplete': 'email',
            'class': 'form-control',
            'style': 'text-transform:lowercase'
        })
    )
    
    # Phone field
    phone = forms.CharField(
        label='Phone number',
        required=True,
        validators=[RegexValidator(
            r'^(\+255|0)[0-9]{9}$',
            message='Please enter a valid Tanzanian phone number (e.g., 0712345678 or +255712345678)'
        )],
        error_messages={
            'required': 'Phone number is required'
        },
        widget=forms.TextInput(attrs={
            'placeholder': '0712 345 678',
            'class': 'form-control'
        })
    )
    
    # Date of birth with HTML5 date input
    date_of_birth = forms.DateField(
        label='Date of birth',
        required=True,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control',
            'style': 'font-size: 16px;'
        }),
        error_messages={
            'required': 'Date of birth is required',
            'invalid': 'Please enter a valid date'
        }
    )
    
    # Message field
    message = forms.CharField(
        label='Message',
        required=False,
        widget=forms.Textarea(attrs={
            'placeholder': 'Write your message here...',
            'class': 'form-control',
            'rows': 4,
            'style': 'text-transform:capitalize'
        })
    )
    
    # Program field
    proram = forms.ModelChoiceField(
        queryset=None,  # Will be set in __init__
        label='Program',
        required=True,
        error_messages={
            'required': 'Please select a program'
        },
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    
    # ==== ADD THESE CHOICE FIELDS EXPLICITLY ====
    
    # Resident field
    resident = forms.ChoiceField(
        label='Region of residence',
        choices=REGION,
        required=True,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    
    # Marital status field
    marital = forms.ChoiceField(
        label='Marital status',
        choices=MARITAL,
        required=True,
        widget=forms.RadioSelect(attrs={
            'class': 'form-check-input'
        })
    )
    
    # Tutorial session field
    tutorial_session = forms.ChoiceField(
        label='Tutorial session',
        choices=TIME,
        required=True,
        widget=forms.RadioSelect(attrs={
            'class': 'form-check-input'
        })
    )
    
    # Accommodation field (CheckboxSelectMultiple for multiple choices)
    accomodation = forms.MultipleChoiceField(
        label='Accommodation preference',
        choices=ACCOMODATION,
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={
            'class': 'form-check-input'
        })
    )
    
    # Disability field
    disability = forms.MultipleChoiceField(
        label='Disability (if any)',
        choices=DISABILITY,
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={
            'class': 'form-check-input'
        })
    )
    
    # Certificate field
    certificate = forms.MultipleChoiceField(
        label='Highest certificate',
        choices=CERTIFICATE,
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={
            'class': 'form-check-input'
        })
    )
    
    # File upload fields
    passport_size = forms.ImageField(
        label='Passport size photo',
        required=False,
        widget=forms.ClearableFileInput(attrs={
            'class': 'form-control'
        })
    )
    
    certificates = forms.FileField(
        label='Certificates (PDF)',
        required=False,
        widget=forms.ClearableFileInput(attrs={
            'class': 'form-control'
        })
    )
    
    class Meta:
        model = Registration
        fields = "__all__"
        # Ondoa widgets dictionary tayari tumefanya override yote
    
    def __init__(self, *args, **kwargs):
        super(DataForm, self).__init__(*args, **kwargs)
        
        # Set queryset for proram field
        from APP1.models import Programs
        self.fields['proram'].queryset = Programs.objects.all()
        
        # Font size and styling
        for field_name, field in self.fields.items():
            if hasattr(field, 'widget') and hasattr(field.widget, 'attrs'):
                # Add form-control class to text/select fields
                if field_name in ['firstname', 'lastname', 'email', 'phone', 'date_of_birth', 'message', 'resident', 'proram']:
                    if 'class' not in field.widget.attrs:
                        field.widget.attrs['class'] = 'form-control'
                
                # Add specific styles
                if field_name in ['firstname', 'lastname']:
                    field.widget.attrs['style'] = 'font-size: 16px; text-transform: capitalize;'
                elif field_name == 'email':
                    field.widget.attrs['style'] = 'font-size: 16px; text-transform: lowercase;'
                elif field_name == 'date_of_birth':
                    field.widget.attrs['style'] = 'font-size: 16px;'
                else:
                    field.widget.attrs['style'] = 'font-size: 16px;'
    
    def clean_email(self):
        """Additional email validation"""
        email = self.cleaned_data.get('email')
        
        if email:
            # Convert to lowercase
            email = email.lower().strip()
            
            # Check for @ symbol
            if '@' not in email:
                raise ValidationError('Email must contain "@" symbol')
            
            # Check for valid format
            if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
                raise ValidationError('Please enter a valid email address (e.g., name@domain.com)')
            
            # Check for spaces
            if ' ' in email:
                raise ValidationError('Email should not contain spaces')
            
            # Check domain
            domain_part = email.split('@')[1]
            if '.' not in domain_part:
                raise ValidationError('Email domain must contain a dot (e.g., .com, .co.tz)')
        
        return email
    
    def clean_firstname(self):
        """Capitalize first name"""
        firstname = self.cleaned_data.get('firstname')
        if firstname:
            # Remove extra spaces
            firstname = ' '.join(firstname.split())
            return firstname.title()
        return firstname
    
    def clean_lastname(self):
        """Capitalize last name"""
        lastname = self.cleaned_data.get('lastname')
        if lastname:
            # Remove extra spaces
            lastname = ' '.join(lastname.split())
            return lastname.title()
        return lastname
    
    def clean_phone(self):
        """Format phone number"""
        phone = self.cleaned_data.get('phone')
        if phone:
            # Remove all non-digit characters except +
            phone = re.sub(r'[^\d+]', '', phone)
            
            # Convert to Tanzanian format
            if phone.startswith('0'):
                phone = '+255' + phone[1:]
            elif phone.startswith('255'):
                phone = '+' + phone
            elif len(phone) == 9:
                phone = '+255' + phone
            
            # Validate length
            if not re.match(r'^\+255[0-9]{9}$', phone):
                raise ValidationError('Please enter a valid Tanzanian phone number')
        
        return phone
