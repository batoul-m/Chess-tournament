from marshmallow import Schema, fields, ValidationError, validates

class PlayerSchema(Schema):
    id = fields.Int(dump_only=True)
    full_name = fields.Str(required=True)
    rating = fields.Int()
    created_at = fields.DateTime(dump_only=True)
    club_id = fields.Int(load_only=True, required=False)
    
    @validates("rating")
    def validate_rating(self, value):
        if value < 0:
            raise ValidationError("Rating must be positive")