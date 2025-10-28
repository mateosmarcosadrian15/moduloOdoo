# -*- coding: utf-8 -*-

from odoo import models, fields, api
class Cliente(models.Model): 
    _name = 'hotel.cliente'
    _rec_name = 'nombreCliente'

    # Atributos
    dniCliente = fields.Char(string='DNI', required=True)
    nombreCliente = fields.Char(string='Nombre', required=True)
    apellidoCliente = fields.Char(string='Apellido',required=True)
    fechaNacimiento = fields.Date(string='Fecha de nacimiento', required=True, default=fields.Date.today)
    

    # Relación entre tablas
    numero_habitacion = fields.One2many('hotel.habitaciones','cliente_habitacion',string='Habitacion')
    reservas_hechas = fields.One2many('hotel.reservas','cliente_reserva',string='Reservas')

class Habitaciones(models.Model):
    _name = 'hotel.habitaciones'
    _rec_name = 'numeroHabitacion'

    numeroHabitacion = fields.Integer(string='Habitacion',required=True)
    ocupada = fields.Boolean(string="Ocupada",required=False)

    cliente_habitacion = fields.Many2one('hotel.clientes',string='Cliente')

 

class Reservas(models.Model):
    _name = 'hotel.reservas'
    _rec_name = "numeroReserva"

    numeroReserva = fields.Integer(string='Reserva',required=True)
    fechaEntrada = fields.Date(string='Fecha de Entrada',required=True)
    fechaSalida = fields.Date(string='Fecha de Salida',required=True)
    precioTotal = fields.Float(string='Precio Total',required=True)

    cliente_reserva = fields.Many2one('hotel.cliente',string='Clientes')


# class hotel(models.Model):
#     _name = 'hotel.hotel'
#     _description = 'hotel.hotel'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

