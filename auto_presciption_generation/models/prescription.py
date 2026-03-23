from odoo import models, fields

class ClinicPrescription(models.Model):
    _name = 'clinic.prescription'
    _description = 'Prescription'

    doctor_id = fields.Many2one('clinic.doctor', string='Doctor', required=True)
    patient_id = fields.Many2one('clinic.patient', string='Patient', required=True)
    date = fields.Date('Date', default=fields.Date.today)
    notes = fields.Text(string="Notes")
    bp = fields.Char('BP')
    hr = fields.Char('HR')
    oxygen = fields.Integer('SpO2')
    weight = fields.Integer('Weight')
    diagnosis = fields.Text(string="Diagnosis")
    line_ids = fields.One2many('clinic.prescription.line','prescription_id','Medicines')


class ClinicPrescriptionLine(models.Model):
    _name = 'clinic.prescription.line'
    _description = 'Prescription Line'

    patient_id = fields.Many2one('clinic.patient', string="Patient")
    doctor_id = fields.Many2one('clinic.doctor', string="Doctor")
    prescription_id = fields.Many2one('clinic.prescription', string='Prescription')
    medicine = fields.Char('Medicine')
    duration = fields.Char('Duration')
