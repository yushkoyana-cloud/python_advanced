from wtforms import Field, ValidationError
from flask import Flask
from flask_wtf import FlaskForm
from wtforms import IntegerField
from wtforms.validators import InputRequired

app = Flask(__name__)


def easy_number_length(form: FlaskForm, field: Field, message='Значение не в диапазоне 10 знаков.'):
    '''Проверяет не только длину, но и на "только цифры".'''
    data = field.data
    if not (str(data).isdigit() and len(str(data)) == 10):
        raise ValidationError(message)


def number_length(min=10, max=10, message=None):
    '''Имеет настраиваемый диапазон по количеству знаков.'''
    if not message:
        message = f'Значение должно быть от {min} до {max} знаков.'
    def _length(form, field):
        data = field.data
        if max < len(str(data)) or len(str(data)) < min:
            raise ValidationError(message)

    return _length


class NumberLength:
    '''По сути тоже самое, но оформлено в виде класса.'''
    def __init__(self, min=10, max=10, message=None):
        self.min = min
        self.max = max
        if not message:
            message = f'Значение должно быть от {min} до {max} знаков.'
        self.message = message

    def __call__(self, form, field):
        data = field.data
        if self.max < len(str(data)) or len(str(data)) < self.min:
            raise ValidationError(self.message)

class RegistrationForm(FlaskForm):
    phone = IntegerField(validators=[InputRequired(message='Обязательное поле!'), NumberLength(min=10, max=10)])

@app.route("/validate", methods=["POST"])
def registration():
    form = RegistrationForm()
    if form.validate_on_submit():
        phone = form.phone.data

        return f"Successfully registered phone +7{phone}"

    return f"Invalid input, {form.errors}", 400


if __name__ == "__main__":
    app.config["WTF_CSRF_ENABLED"] = False
    app.run(debug=True)
