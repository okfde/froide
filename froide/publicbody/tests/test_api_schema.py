from drf_spectacular.generators import SchemaGenerator


def test_public_body_parent_and_root_are_nullable_in_schema():
    # Top-level public bodies have no parent and no root, and the API
    # returns null for both, so the schema must say they are nullable.
    schema = SchemaGenerator().get_schema(request=None, public=True)
    for component in ("PublicBody", "PublicBodyList"):
        properties = schema["components"]["schemas"][component]["properties"]
        for field in ("parent", "root"):
            assert properties[field].get("nullable") is True, (component, field)
