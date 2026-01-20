from marshmallow import Schema, fields

class ClubSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    city = fields.Str()
    created_at = fields.DateTime(dump_only=True)