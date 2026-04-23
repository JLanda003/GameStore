import re
from rest_framework import serializers

class Validations:
  def validate_email(self, data):
    """
      Valida un correo electronico\n
      Retorna el correo electronico en caso de ser correcto\n
      Emite un error de serialización cuando es incorrecto
    """
    email = data.strip().lower()
    
    #Expresion regular para correo electronico
    pattern = r'^[a-z0-9._%+-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}$'

    if not re.fullmatch(pattern, email):
      raise serializers.ValidationError('Email inválido')

    return email

  def validate_phone(self, data):
    """
      Valida un número de telefono\n
      Retorna el número en caso de ser correcto\n
      Emite un error de serialización cuando es incorrecto
    """
    phone = data.strip()

    #Expresion regular para número telefonico
    pattern = re.compile(r"^\s*(?:\+?(\d{1,3}))?[-. (]*(\d{3})[-. )]*(\d{3})[-. ]*(\d{4})(?: *x(\d+))?\s*$")

    if pattern.match(phone):
      raise serializers.ValidationError('Telefono inválido')

    return phone

  def validate_curp(self, value):
    """
      Valida una CURP mexicana según el formato oficial.\n
      Retorna la CURP en caso de ser correcta\n
      Emite un error de serialización cuando es incorrecta
    """
    if not isinstance(value, str):
        return False

    curp = value.strip().upper()

    # Expresión regular oficial para CURP
    pattern = re.compile(
        r'^[A-Z]{1}[AEIOU]{1}[A-Z]{2}'      # Letras iniciales
        r'\d{2}(0[1-9]|1[0-2])'             # Mes válido
        r'(0[1-9]|[12]\d|3[01])'            # Día válido
        r'[HMX]{1}'                         # Sexo H-Hombre/M-Mujer/X-Indefinido
        r'(AS|BC|BS|CC|CL|CM|CS|CH|DF|DG|'
        r'GT|GR|HG|JC|MC|MN|MS|NT|NL|OC|PL|'
        r'QT|QR|SP|SL|SR|TC|TS|TL|VZ|YN|ZS|NE)'  # Estado
        r'[B-DF-HJ-NP-TV-Z]{3}'              # Consonantes internas
        r'[0-9A-Z]{1}'                       # Homoclave
        r'\d{1}$'                            # Dígito verificador
    )

    if pattern.match(curp):
        raise serializers.ValidationError('Formato de CURP, no es valido')

    return curp

  def validate_key(self, value):
    key = value.strip().upper()

    pattern = re.compile(
      r'^[A-Z]{3}[0-9]{2}[-]{1}'
      r'[0-9]{3}[A-Z]{2}[-]{1}'
      r'[A-Z]{3}[0-9]{2}[-]{1}'
      r'[0-9]{3}[A-Z]{2}[-]{1}'
      r'[0-9]{3}[A-Z]{2}[-]{1}'
      r'[A-Z]{3}[0-9]{2}[-]{1}'
      r'[0-9]{3}[A-Z]{2}[-]{1}'
      r'[A-Z]{3}[0-9]{2}$'
    )

    if not re.fullmatch(pattern, key):
      raise serializers.ValidationError('Llave inválida')

    return key

  def validate_downloadUrl(self, value):
    downloadUrl = value.strip().lower()

    pattern = re.compile(
      r'[https://downloadgame.com/?]{1}[a-z]{10}[0-9]{2}'
      r'[.]{1}[0-1]{10}[.]{1}[a-z]{2}'
    )

    if not re.fullmatch(pattern, downloadUrl):
      raise serializers.ValidationError('Url de descarga inválido')

    return downloadUrl