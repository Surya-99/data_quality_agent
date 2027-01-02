def test_package_is_importable():
    import dq_agent

    assert dq_agent.__name__ == "dq_agent"
