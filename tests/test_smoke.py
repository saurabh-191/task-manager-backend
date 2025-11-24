def test_import_app():
    import importlib
    app = importlib.import_module('app')
    assert hasattr(app, 'create_app')
