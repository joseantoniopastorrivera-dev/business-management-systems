# -*- coding: utf-8 -*-

from odoo import models, fields, api # type: ignore
from dateutil.relativedelta import *
from datetime import date

class aparcamiento(models.Model):
    _name = 'garaje.aparcamiento'
    _description = 'Permite definir las características de un aparcamiento'

    # campo descriptivo a la hora de buscar o relacionar. Este es el campo
    # por defecto con el que va a trabajar Odoo cuando realicemos una
    # búsqueda.
    name = fields.Char(string='Dirección', required=True)
    plazas = fields.Integer(string='Plazas', required=True)
    
    # relaciones entre tablas. 1 aparcamiento puede tener n coches. Por convenio,
    # se utiliza <nombre_clase>_ids (cuando son muchos) y <nombre_clase>_id 
    # (cuando es solo 1). En este caso, sería la primera opción. El 2º campo
    # del método One2many 'aparcamiento_id' es la propiedad que referenciará
    # a la relación Many2one en la clase coche.
    coche_ids = fields.One2many('garaje.coche', 'aparcamiento_id', string='Coches')

class coche(models.Model):
    _name = 'garaje.coche'
    _description = 'Permite definir las características de un coche'
    # _order es un campo especial que me permite ordenar los datos de esta clase
    # por el campo de la clase que le indique, en este caso es el campo 'name'.
    _order = 'name'

    # el atributo 'size' indica la logitud máxima que tendrá el campo 'name' que,
    # en este caso, representa a la matrícula del coche. Indicar que 'Matrícula'
    # es un string es opcional ya que sabe que es de ese tipo por la posición
    # del argumento.
    name = fields.Char(string='Matrícula', required=True, size=7)
    modelo = fields.Char(string='Modelo', required=True)
    # el tipo 'Date' es solo una fecha y el tipo 'Datetime' es fecha y hora
    construido = fields.Date(string='Fecha de construcción')
    # el segundo argumento es una tupla. El primer número indica los dígitos que
    # tendrá la parte entera más la coma decimal. El segundo número, indica los 
    # dígitos decimales que tendrá. Por último, se muestra la ayuda del campo 
    # con el atributo help.
    consumo = fields.Float('Consumo', (4,1), default=0.0, help='Consumo promedio cada 100 km')
    averiado = fields.Boolean(string='Averiado', default=False)
    # este campo será computado. Eso quiere decir que este campo no lo va a introducir
    # el usuario, sino que lo vamos a calcular nosotros con la función '_get_annos',
    # la cual calculará la diferencia entre el año de fabricación y el año actual.
    annos = fields.Integer('Años', compute='_get_annos')
    # con el tipo Text puedo meter descripciones que puedan ocupar varias líneas
    descripcion = fields.Text("Descripción")
    
    # relaciones entre tablas
    aparcamiento_id = fields.Many2one('garaje.aparcamiento', string='Aparcamiento')
    mantenimiento_ids = fields.Many2many('garaje.mantenimiento', string='Mantenimientos')
    
    # le paso como parámetro el parámetro del cual depende los años de construcción del
    # coche, es decir, cuando se modifique el campo 'construido', se va a disparar
    # automáticamente la ejecución de la función '_get_annos'.
    @api.depends('construido')
    # se define la función, comenzando por '_' para indicar que es privada. El parámetro 
    # self no representa a un objeto, representa a una colección de objetos. Esto está pensado
    # para que podamos invocar funciones con conjuntos de datos, es decir, en este caso, self
    # siempre va a ser una colección de 0 a n coches. Por tanto, como siempre recibirá un array
    # la función, siempre hay que poner el bucle for para recorrerse todos los elementos del array.
    def _get_annos(self):
        for coche in self:
            hoy = date.today()
            coche.annos = relativedelta(hoy, coche.construido).years
    
    # restricciones SQL, mismo formato que en la base de datos.
    # todas las restricciones SQL se meterán en un array de tuplas de tres elementos, dentro del
    # atributo '_sql_constraints'. Estos 3 elementos serán '(name, definición_sql, mensaje)'. El
    # valor 'name' será el nombre que le damos a la restricción. El valor 'definición_sql' será 
    # la sentencia SQL que aplicará la restricción. El último valor 'mensaje' será el mensaje 
    # que se le mostrará al usuario cuando el valor introducido no cumpla con la restricción
    # establecida.
    _sql_constraints=[('name_uniq', 'unique(name)', 'La matrícula ya existe')] 
    
    class mantenimiento (models.Model):
        _name = 'garaje.mantenimiento'
        _description = 'Permite definir mantenimientos rutinarios'
        _order = 'fecha'
        
        # se verá este campo más adelante. De momento, no lo vamos a utilizar
        #name = fields.Char()
        fecha = fields.Date(string = 'Fecha', required=True, default = fields.date.today())
        tipo = fields.Selection(string = 'Tipo', selection=[
            {'l','Lavar'},{'r','Revisión'},{'m','Mecánica'},{'p','Pintura'}], default = 'l')
        # se muestra la ayuda del campo con el atributo help
        coste = fields.Float('Coste', (8,2), help='Coste total del mantenimiento')
        
        # relaciones entre tablas
        coche_ids = fields.Many2many('garaje.coche', string='Coches')
        
        def _compute_display_name(self):
            resultados=[]                
            for mantenimiento in self:
                mantenimiento.display_name = f'{len(mantenimiento.coche_ids)} coches - {mantenimiento.coste} €'
       