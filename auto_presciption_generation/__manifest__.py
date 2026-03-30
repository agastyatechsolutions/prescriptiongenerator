{
    'name': 'Clinic Prescriptions and Receipts Generator',
    'version': '16.0.1.0',
    'category': 'Medical',
    'author': "Agastya Tech Solutions",
    'website': 'https://www.agastyatechsolutions.com/',
    'summary': 'Auto Prescription and Receipt Generator for Clinic',
    'description': 'Manage Doctors, Patients, and Prescriptions details with printable templates also generates doctor receipt',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/clinic_doctor_views.xml',
        'views/clinic_patient_views.xml',
        'views/clinic_prescription_views.xml',
        'views/clinic_receipt_views.xml',
        'views/clinic_menus.xml',
        'reports/clinic_prescription_report.xml',
        'reports/clinic_prescription_report_template.xml',
        'reports/clinic_receipt_template.xml'
    ],
    'images': ['static/description/agastya_tech_solutions.gif'],
    'installable': True,
    'application': True
}
