from pathlib import Path

from bob.core import bind_model_namespace
from bob.template import (
    EquipmentFromTemplate,
    config_from_yaml,
)

model_name = Path(__file__).stem
_namespace = bind_model_namespace("ex", f"urn:ex/{model_name}/")


def test_fail_create_system_from_yaml(bob_fixture):
    yaml_path = Path(__file__).parent / "yaml_templates" / "vavcontroller.yaml"

    c = config_from_yaml(str(yaml_path))
    cgm = EquipmentFromTemplate(config=c)


def test_create_system_from_yaml(bob_fixture):
    yaml_path = Path(__file__).parent / "yaml_templates" / "vavcontroller_noSchema.yaml"

    c = config_from_yaml(str(yaml_path))
    cgm = EquipmentFromTemplate(config=c)
