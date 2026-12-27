from email.message import Message

from chris_plugin.tool.chris_plugin_info import _plugin_metadata, strip_version


def test_strip_version():
    assert strip_version("chris_plugin") == "chris_plugin"
    assert strip_version("chris_plugin~=0.0.7") == "chris_plugin"
    assert strip_version("chris_plugin<=0.0.7") == "chris_plugin"
    assert strip_version("chris_plugin>=0.0.7") == "chris_plugin"
    assert strip_version("chris_plugin==0.0.7") == "chris_plugin"
    assert strip_version("chris_plugin>0.0.7") == "chris_plugin"
    assert strip_version("chris_plugin<0.0.7") == "chris_plugin"
    assert strip_version("chris_plugin (~=0.0.9)") == "chris_plugin"


def test_legacy_metadata_takes_precedence():
    metadata = Message()
    metadata["Summary"] = "Example plugin"
    metadata["Home-page"] = "https://example.org/old"
    metadata["Project-URL"] = "Documentation, https://example.org/docs"
    metadata["License"] = "MIT"
    assert _plugin_metadata(metadata) == {
        "description": "Example plugin",
        "documentation": "https://example.org/old",
        "license": "MIT",
    }


def test_project_urls_and_license_expression():
    metadata = Message()
    metadata["Project-URL"] = "Source, https://example.org/repo"
    metadata["Project-URL"] = "Homepage, https://example.org"
    metadata["Project-URL"] = "Documentation, https://example.org/docs?a=1,2"
    metadata["License-Expression"] = "Apache-2.0"
    fields = _plugin_metadata(metadata)
    assert fields["documentation"] == "https://example.org/docs?a=1,2"
    assert fields["license"] == "Apache-2.0"


def test_homepage_fallback():
    metadata = Message()
    metadata["Project-URL"] = "invalid entry"
    metadata["Project-URL"] = "Home Page, https://example.org"
    assert _plugin_metadata(metadata)["documentation"] == "https://example.org"


def test_missing_metadata():
    assert _plugin_metadata(Message()) == {
        "description": None,
        "documentation": None,
        "license": None,
    }
