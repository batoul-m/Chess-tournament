from marshmallow import Schema, fields

class TournamentSchema(Schema):
    id = fields.Int(dump_only=True)
    club_id = fields.Int(required=True)
    name = fields.Str(required=True)
    year = fields.Int(dump_only=True)
    start_date = fields.DateTime()