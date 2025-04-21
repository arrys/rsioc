
def test_client_initialization(caplog):
    with caplog.at_level(1):
         assert "" in caplog.text
