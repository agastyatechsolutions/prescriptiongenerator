from odoo import models, fields

class ClinicPatient(models.Model):
    _name = 'clinic.patient'
    _description = 'Patient'

    name = fields.Char('Name', required=True)
    age = fields.Integer('Age')
    gender = fields.Selection([('male','Male'),('female','Female')], string='Gender')
    phone = fields.Char('Phone')


    line_ids = fields.One2many(
        'clinic.prescription.line', 'patient_id', string="Medicines"
    )
