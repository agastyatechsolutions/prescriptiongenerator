from odoo import models, fields

class ClinicDoctor(models.Model):
    _name = 'clinic.doctor'
    _description = 'Doctor'

    name = fields.Char('Name', required=True)
    specialization = fields.Char('Specialization')
    phone = fields.Char('Phone')
    reg_number = fields.Char('Registration Number')
    email= fields.Char('Email')
    hospital_name = fields.Char('Hospital Name')
    hospital_address = fields.Char('Hospital Address')
    stamp = fields.Binary("Doctor Stamp")  # Image field
    signature = fields.Binary("Doctor Signature")  # Image field
    paid_mark = fields.Binary("Doctor paid_mark")  # Image field
