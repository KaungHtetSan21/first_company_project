{
    'name': 'First Company Project',
    'version': '1.0',


    'depends': ['purchase','account','hr'],
    'data': [
        'views/purchase_action.xml',   # 👈 action FIRST
        'views/purchase_order_views.xml',
        'views/purchase_menu.xml', 
    ],
    'installable': True,
    'application': True,
}
