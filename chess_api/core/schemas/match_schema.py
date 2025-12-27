from marshmallow import Schema, fields, validates_schema, ValidationError

class MatchSchema(Schema):
    id = fields.Int(dump_only=True)
    tournament_id = fields.Int(required=True)
    player1_id = fields.Int(required=True)
    player2_id = fields.Int(required=True)
    status = fields.Str()
    result = fields.Str()
    player1_score = fields.Float()
    player2_score = fields.Float()

    @validates_schema
    def validate_players(self, data, **kwargs):
        if data["player1_id"] == data["player2_id"]:
            raise ValidationError("Players must be different")   