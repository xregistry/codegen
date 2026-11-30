"""Test the Python code generation and integration with the generated code."""

import copy
import asyncio
import platform
import re
import subprocess
import sys
import os
import tempfile
import json
from datetime import datetime
import pytest

project_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), '../..'))
sys.path.insert(0, project_root)  # Prioritize local xregistry over installed version

import xrcg


# this test invokes the xregistry command line tool to generate a C# proxy and a consumer
# and then builds the proxy and the consumer and runs a prepared test that integrates both

def run_python_test(xreg_file: str, output_dir: str, projectname: str, style: str):
    """
    Run python test via make

    Args:
        xreg_file (str): The path to the xregistry file.
        output_dir (str): The output directory for the generated files.
        projectname (str): The name of the project.
        style (str): The style of the generated code.

    Returns:
        None
    """

    sys.argv = ['xrcg', 'generate',
                '--definitions', xreg_file,
                '--output', output_dir,
                '--projectname', projectname,
                '--style', style,
                '--language', "py"]
    print(f"sys.argv: {sys.argv}")
    assert xrcg.cli() == 0
    use_shell = platform.system() == 'Windows'
    subprocess.check_call(['make', 'test', '-C', output_dir], cwd=os.path.dirname(__file__), shell=use_shell)


def test_ehproducer_contoso_erp_py():
    """ Test the EventHub producer for Contoso ERP. """
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/contoso-erp.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_ehproducer_contoso_erp_py", "ehproducer")


def test_ehproducer_fabrikam_motorsports_py():
    """ Test the EventHub producer for Fabrikam Motorsports."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/fabrikam-motorsports.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_ehproducer_fabrikam_motorsports_py", "ehproducer")


def test_ehproducer_inkjet_py():
    """ Test the EventHub producer for Inkjet."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/inkjet.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_ehproducer_inkjet_py", "ehproducer")


def test_ehproducer_lightbulb_py():
    """ Test the EventHub producer for Lightbulb. """
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(
            project_root, "test/xreg/lightbulb.xreg.json"), tmpdirname, "test_ehproducer_lightbulb_py", "ehproducer")
        
def test_ehproducer_lightbulb_amqp_py():
    """ Test the EventHub producer for Lightbulb. """
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(
            project_root, "test/xreg/lightbulb-amqp.xreg.json"), tmpdirname, "test_ehproducer_lightbulb_amqp_py", "ehproducer")

def test_ehconsumer_contoso_erp_py():
    """ Test the EventHub consumer for Contoso ERP."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/contoso-erp.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_ehconsumer_contoso_erp_py", "ehconsumer")


def test_ehconsumer_fabrikam_motorsports_py():
    """ Test the EventHub consumer for Fabrikam Motorsports."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/fabrikam-motorsports.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_ehconsumer_fabrikam_motorsports_py", "ehconsumer")


def test_ehconsumer_inkjet_py():
    """ Test the EventHub consumer for Inkjet."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/inkjet.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_ehconsumer_inkjet_py", "ehconsumer")


def test_ehconsumer_lightbulb_py():
    """ Test the EventHub consumer for Lightbulb."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(
            project_root, "test/xreg/lightbulb.xreg.json"), tmpdirname, "test_ehconsumer_lightbulb_py", "ehconsumer")


def test_kafkaproducer_contoso_erp_py():
    """ Test the Kafka producer for Contoso ERP."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/contoso-erp.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_kafkaproducer_contoso_erp_py", "kafkaproducer")


def test_kafkaproducer_fabrikam_motorsports_py():
    """ Test the Kafka producer for Fabrikam Motorsports."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/fabrikam-motorsports.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_kafkaproducer_fabrikam_motorsports_py", "kafkaproducer")


def test_kafkaproducer_inkjet_py():
    """ Test the Kafka producer for Inkjet."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/inkjet.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_kafkaproducer_inkjet_py", "kafkaproducer")


def test_kafkaproducer_inkjet_jstruct_py():
    """ Test the Kafka producer for Inkjet with JSON Structure schema."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/inkjet-jstruct.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_kafkaproducer_inkjet_jstruct_py", "kafkaproducer")


def test_kafkaproducer_lightbulb_py():
    """ Test the Kafka producer for Lightbulb."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/lightbulb.xreg.json"),
                        tmpdirname, "test_kafkaproducer_lightbulb_py", "kafkaproducer")


def test_kafkaproducer_dwd_py():
    """ Test the Kafka producer for DWD weather data with endpoint-level Kafka key templates."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/dwd.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_kafkaproducer_dwd_py", "kafkaproducer")


def test_kafkaconsumer_contoso_erp_py():
    """ Test the Kafka consumer for Contoso ERP."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/contoso-erp.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_kafkaconsumer_contoso_erp_py", "kafkaconsumer")


def test_kafkaconsumer_fabrikam_motorsports_py():
    """ Test the Kafka consumer for Fabrikam Motorsports."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/fabrikam-motorsports.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_kafkaconsumer_fabrikam_motorsports_py", "kafkaconsumer")


def test_kafkaconsumer_inkjet_py():
    """ Test the Kafka consumer for Inkjet."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/inkjet.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_kafkaconsumer_inkjet_py", "kafkaconsumer")


def test_kafkaconsumer_lightbulb_py():
    """ Test the Kafka consumer for Lightbulb."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/lightbulb.xreg.json"),
                        tmpdirname, "test_kafkaconsumer_lightbulb_py", "kafkaconsumer")


def test_amqpproducer_lightbulb_py():
    """ Test the AMQP producer for Lightbulb."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/lightbulb-amqp.xreg.json"),
                        tmpdirname, "test_amqpproducer_lightbulb_py", "amqpproducer")


def test_amqpproducer_contoso_erp_py():
    """ Test the AMQP producer for Contoso ERP."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/contoso-erp.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_amqpproducer_contoso_erp_py", "amqpproducer")


def test_amqpconsumer_lightbulb_py():
    """ Test the AMQP consumer for Lightbulb."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/lightbulb-amqp.xreg.json"),
                        tmpdirname, "test_amqpconsumer_lightbulb_py", "amqpconsumer")


def test_amqpconsumer_contoso_erp_py():
    """ Test the AMQP consumer for Contoso ERP."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/contoso-erp.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_amqpconsumer_contoso_erp_py", "amqpconsumer")


def test_mqttclient_lightbulb_py():
    """ Test the MQTT client for Lightbulb."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/lightbulb.xreg.json"),
                        tmpdirname, "test_mqttclient_lightbulb_py", "mqttclient")


def test_mqttclient_contoso_erp_py():
    """ Test the MQTT client for Contoso ERP."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/contoso-erp.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_mqttclient_contoso_erp_py", "mqttclient")


def test_mqttclient_fabrikam_motorsports_py():
    """ Test the MQTT client for Fabrikam Motorsports."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/fabrikam-motorsports.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_mqttclient_fabrikam_motorsports_py", "mqttclient")


def test_mqttclient_inkjet_py():
    """ Test the MQTT client for Inkjet."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/inkjet.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_mqttclient_inkjet_py", "mqttclient")


def test_mqttclient_protocoloptions_py():
    """ Test the MQTT client with MQTT/5.0 protocoloptions (qos/retain/topic_name)."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/mqtt-protocoloptions.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_mqttclient_protocoloptions_py", "mqttclient")


def test_mqttclient_plain_py():
    """ Test the MQTT client for an envelope-less (plain JSON) consumer message group (issue 487)."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/mqtt-plain.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_mqttclient_plain_py", "mqttclient")


def test_sbproducer_lightbulb_py():
    """ Test the Service Bus producer for Lightbulb."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/lightbulb.xreg.json"),
                        tmpdirname, "test_sbproducer_lightbulb_py", "sbproducer")


def test_sbproducer_contoso_erp_py():
    """ Test the Service Bus producer for Contoso ERP."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/contoso-erp.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_sbproducer_contoso_erp_py", "sbproducer")


def test_sbproducer_fabrikam_motorsports_py():
    """ Test the Service Bus producer for Fabrikam Motorsports."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/fabrikam-motorsports.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_sbproducer_fabrikam_motorsports_py", "sbproducer")


def test_sbproducer_inkjet_py():
    """ Test the Service Bus producer for Inkjet."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/inkjet.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_sbproducer_inkjet_py", "sbproducer")


@pytest.mark.skip(reason="Flaky test: Service Bus consumer dispatcher times out intermittently")
def test_sbconsumer_lightbulb_py():
    """ Test the Service Bus consumer for Lightbulb."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/lightbulb.xreg.json"),
                        tmpdirname, "test_sbconsumer_lightbulb_py", "sbconsumer")


@pytest.mark.skip(reason="Flaky test: Service Bus consumer dispatcher times out intermittently in CI")
def test_sbconsumer_contoso_erp_py():
    """ Test the Service Bus consumer for Contoso ERP."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/contoso-erp.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_sbconsumer_contoso_erp_py", "sbconsumer")


@pytest.mark.skip(reason="Flaky test: Service Bus consumer dispatcher times out intermittently in CI")
def test_sbconsumer_fabrikam_motorsports_py():
    """ Test the Service Bus consumer for Fabrikam Motorsports."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/fabrikam-motorsports.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_sbconsumer_fabrikam_motorsports_py", "sbconsumer")


@pytest.mark.skip(reason="Flaky test: Service Bus consumer dispatcher times out intermittently in CI")
def test_sbconsumer_inkjet_py():
    """ Test the Service Bus consumer for Inkjet."""
    tmpdirname = tempfile.mkdtemp()
    run_python_test(os.path.join(project_root, "test/xreg/inkjet.xreg.json".replace(
            '/', os.sep)), tmpdirname, "test_sbconsumer_inkjet_py", "sbconsumer")

def _generate_with_template_args(xreg_file, output_dir, projectname, style, template_args):
    """Run xrcg generate with --template-args; no build/test step."""
    argv = ['xrcg', 'generate',
            '--definitions', xreg_file,
            '--output', output_dir,
            '--projectname', projectname,
            '--style', style,
            '--language', 'py']
    for kv in template_args:
        argv += ['--template-args', kv]
    sys.argv = argv
    assert xrcg.cli() == 0


def _generate_python_project(xreg_relpath, style, project_prefix, template_args=None):
    """Generate a Python project from a repository fixture and return its path."""
    import uuid

    tmpdirname = tempfile.mkdtemp()
    projectname = f"{project_prefix}_{uuid.uuid4().hex[:8]}"
    _generate_with_template_args(
        os.path.join(project_root, xreg_relpath.replace('/', os.sep)),
        tmpdirname,
        projectname,
        style,
        template_args or [],
    )
    return tmpdirname, projectname


def _load_generated_python_module_from_path(module_path, extra_paths=None):
    """Load a generated Python module from disk with temporary import paths."""
    import importlib.util
    import uuid

    old_sys_path = sys.path[:]
    try:
        for extra_path in reversed(extra_paths or []):
            sys.path.insert(0, extra_path)
        module_dir = os.path.dirname(module_path)
        if module_dir:
            sys.path.insert(0, module_dir)
        spec = importlib.util.spec_from_file_location(
            f"generated_{uuid.uuid4().hex}",
            module_path,
        )
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path[:] = old_sys_path


def _generate_python_sample(xreg_relpath, style, project_prefix):
    """Generate a Python sample and return its source plus import search paths."""
    import glob

    tmpdirname, projectname = _generate_python_project(xreg_relpath, style, project_prefix)
    sample_files = glob.glob(os.path.join(tmpdirname, "**", "sample.py"), recursive=True)
    assert sample_files, f"no sample.py emitted under {tmpdirname}"
    src_dirs = sorted(
        path
        for path in glob.glob(os.path.join(tmpdirname, "**", "src"), recursive=True)
        if os.path.isdir(path)
    )
    sample_file = sample_files[0]
    sample_src = open(sample_file, encoding="utf-8").read()
    return projectname, sample_file, sample_src, src_dirs


def _generate_python_project_from_document(document, style, project_prefix, template_args=None):
    """Generate a Python project from an inline xRegistry document."""
    with tempfile.NamedTemporaryFile("w", suffix=".xreg.json", delete=False, encoding="utf-8") as fp:
        json.dump(document, fp)
        manifest_path = fp.name
    try:
        tmpdirname = tempfile.mkdtemp()
        import uuid
        projectname = f"{project_prefix}_{uuid.uuid4().hex[:8]}"
        _generate_with_template_args(
            manifest_path,
            tmpdirname,
            projectname,
            style,
            template_args or [],
        )
        return tmpdirname, projectname
    finally:
        os.unlink(manifest_path)


@pytest.mark.parametrize("xreg_relpath", [
    "test/xreg/inkjet.xreg.json",
    "test/xreg/inkjet-jstruct.xreg.json",
])
@pytest.mark.parametrize("style", ["kafkaproducer", "mqttclient", "amqpproducer"])
def test_python_generated_sources_are_reproducible_across_hash_seeds(xreg_relpath, style, tmp_path):
    """Compare production sources; Avro sample tests contain random test values."""
    environment = os.environ.copy()
    environment["PYTHONPATH"] = os.pathsep.join(filter(None, [
        project_root, environment.get("PYTHONPATH"),
    ]))
    baseline = None
    for seed in ("1", "2", "3"):
        environment["PYTHONHASHSEED"] = seed
        output_dir = tmp_path / f"seed{seed}"
        result = subprocess.run(
            [
                sys.executable, "-m", "xrcg", "generate",
                "--definitions", os.path.join(project_root, xreg_relpath.replace("/", os.sep)),
                "--output", str(output_dir),
                "--projectname", "test_schema_order",
                "--style", style,
                "--language", "py",
            ],
            cwd=project_root,
            env=environment,
            capture_output=True,
            text=True,
            timeout=120,
        )
        assert result.returncode == 0, result.stdout + result.stderr
        python_files = list(output_dir.rglob("*.py"))
        assert python_files, f"No Python files generated for {style}"
        assert any(path.name == "__init__.py" for path in python_files)
        for path in python_files:
            compile(path.read_bytes(), str(path), "exec")
        generated = {
            str(path.relative_to(output_dir)): path.read_bytes()
            for path in python_files
            if "src" in path.relative_to(output_dir).parts
        }
        assert generated, f"No production Python sources generated for {style}"
        if baseline is not None:
            changed = sorted(
                path for path in baseline.keys() | generated.keys()
                if baseline.get(path) != generated.get(path)
            )
            assert not changed, f"{style}, hash seed {seed}: changed production sources {changed}"
        baseline = generated


def _create_generated_python_data_instance(xreg_relpath):
    """Create one generated Python data instance from the emitted data tests."""
    import glob

    tmpdirname, _ = _generate_python_project(xreg_relpath, "kafkaproducer", "test_data_bytes")
    src_dirs = sorted(
        path
        for path in glob.glob(os.path.join(tmpdirname, "**", "src"), recursive=True)
        if os.path.isdir(path)
    )
    test_modules = glob.glob(os.path.join(tmpdirname, "*_data", "tests", "test_*.py"))
    assert test_modules, f"no generated data tests emitted under {tmpdirname}"
    for test_module in test_modules:
        module = _load_generated_python_module_from_path(test_module, extra_paths=src_dirs)
        for candidate in vars(module).values():
            if isinstance(candidate, type) and hasattr(candidate, "create_instance"):
                instance = candidate.create_instance()
                if hasattr(instance, "to_byte_array"):
                    return instance
    raise AssertionError(f"no generated data test helper found under {tmpdirname}")


@pytest.mark.parametrize("target,expected_audience", [
    ("eventhubs", "https://eventhubs.azure.net/.default"),
    ("servicebus", "https://servicebus.azure.net/.default"),
])
def test_amqpproducer_azure_cbs_codegen(target, expected_audience):
    """Codegen-only: --template-args azure_cbs_target={eventhubs,servicebus}
    emits a syntactically valid producer with the CBS reactor handler wired in
    and the correct audience.
    """
    import ast, glob
    tmpdirname = tempfile.mkdtemp()
    _generate_with_template_args(
        os.path.join(project_root, "test/xreg/lightbulb-amqp.xreg.json"),
        tmpdirname,
        "test_cbs_" + target,
        "amqpproducer",
        ["azure_cbs_target=" + target],
    )
    producer_files = glob.glob(os.path.join(tmpdirname, "**", "producer.py"), recursive=True)
    assert producer_files, "no producer.py emitted under " + tmpdirname
    src = open(producer_files[0], encoding="utf-8").read()
    ast.parse(src)
    assert "_CbsAzureHandler" in src, "CBS handler missing from generated producer"
    assert "from azure.core.credentials import TokenCredential" in src
    assert expected_audience in src, f"expected audience {expected_audience!r} not in generated producer"
    # pyproject must include azure deps
    pyproject_files = glob.glob(os.path.join(tmpdirname, "**", "pyproject.toml"), recursive=True)
    assert pyproject_files, "no pyproject.toml emitted"
    pyp = None
    for pyproject_file in pyproject_files:
        content = open(pyproject_file, encoding="utf-8").read()
        if "python-qpid-proton" in content:
            pyp = content
            break
    assert pyp is not None, "producer pyproject.toml not emitted"
    assert "azure-identity" in pyp
    assert "azure-core" in pyp


def test_amqpproducer_azure_cbs_invalid_target_fails():
    """Invalid azure_cbs_target value must abort producer.py generation."""
    import glob
    tmpdirname = tempfile.mkdtemp()
    try:
        _generate_with_template_args(
            os.path.join(project_root, "test/xreg/lightbulb-amqp.xreg.json"),
            tmpdirname,
            "test_cbs_bad",
            "amqpproducer",
            ["azure_cbs_target=bogus"],
        )
    except (Exception, SystemExit):
        pass
    producer_files = glob.glob(os.path.join(tmpdirname, "**", "producer.py"), recursive=True)
    assert not producer_files, (
        "producer.py must not be generated when azure_cbs_target is invalid; "
        "found: " + repr(producer_files)
    )


def test_amqpproducer_no_azure_cbs_has_no_azure_deps():
    """Without azure_cbs_target, no azure imports must leak into the producer."""
    import glob
    tmpdirname = tempfile.mkdtemp()
    _generate_with_template_args(
        os.path.join(project_root, "test/xreg/lightbulb-amqp.xreg.json"),
        tmpdirname,
        "test_cbs_off",
        "amqpproducer",
        [],
    )
    producer_files = glob.glob(os.path.join(tmpdirname, "**", "producer.py"), recursive=True)
    src = open(producer_files[0], encoding="utf-8").read()
    assert "azure.core.credentials" not in src
    assert "_CbsAzureHandler" not in src
    pyproject_files = glob.glob(os.path.join(tmpdirname, "**", "pyproject.toml"), recursive=True)
    pyp = open(pyproject_files[0], encoding="utf-8").read()
    assert "azure-identity" not in pyp


def test_amqpproducer_password_mode_uses_artemis_safe_blocking_sender():
    """Password-mode AMQP producers must use the Artemis-safe blocking sender path."""
    src = _generate_amqp_producer_src("test/xreg/lightbulb-amqp.xreg.json")
    assert "from proton.reactor import AtMostOnce" in src
    assert "def _init_blocking_sender(self) -> None:" in src
    assert "self._blocking_sender_is_presettled = sender_options is not None" in src
    assert "def _send_via_blocking_sender(self, amqp_msg: Message, timeout: float = 30.0) -> None:" in src
    assert "connection_timeout = 120 if self.username and self.password else 30" in src
    assert "sender_options = AtMostOnce() if self.username and self.password else None" in src
    assert "self._sender = self._connection.create_sender(self.address, options=sender_options)" in src
    assert "self._sender.send(amqp_msg, timeout=timeout)" in src
    assert "self._sender.link.queued == 0" in src
    assert "self._connection.conn.transport.pending() == 0" in src
    assert 'msg=f"Flushing sender {self._sender.link.name} transport"' in src
    assert "self._send_via_blocking_sender(amqp_msg)" in src
    assert "self._connection.create_sender(self.address)\n" not in src
    assert "BlockingConnection(connection_url, timeout=30)" not in src


def _generate_amqp_producer_src(xreg_relpath="test/xreg/lightbulb-amqp.xreg.json", template_args=None):
    """Generate the Python AMQP producer for the given fixture and return
    the contents of the generated producer.py as a string.
    """
    import glob
    tmpdirname = tempfile.mkdtemp()
    _generate_with_template_args(
        os.path.join(project_root, xreg_relpath.replace('/', os.sep)),
        tmpdirname,
        "test_amqp_introspect",
        "amqpproducer",
        template_args or [],
    )
    producer_files = glob.glob(os.path.join(tmpdirname, "**", "producer.py"), recursive=True)
    assert producer_files, "no producer.py emitted under " + tmpdirname
    return open(producer_files[0], encoding="utf-8").read()


def _generate_amqp_producer_src_from_document(document):
    """Generate the Python AMQP producer for an inline xRegistry document."""
    with tempfile.NamedTemporaryFile("w", suffix=".xreg.json", delete=False, encoding="utf-8") as fp:
        json.dump(document, fp)
        manifest_path = fp.name
    try:
        return _generate_amqp_producer_src(manifest_path)
    finally:
        os.unlink(manifest_path)


def _generate_python_entrypoint_from_document(document, style, entrypoint_name, template_args=None):
    """Generate a Python entrypoint file from an inline xRegistry document."""
    import glob

    tmpdirname, _ = _generate_python_project_from_document(
        document,
        style,
        f"test_{style}",
        template_args=template_args,
    )
    entrypoint_files = glob.glob(os.path.join(tmpdirname, "**", entrypoint_name), recursive=True)
    assert entrypoint_files, f"no {entrypoint_name} emitted under {tmpdirname}"
    return tmpdirname, entrypoint_files[0]


def _generate_kafka_producer_src_from_document(document):
    """Generate the Python Kafka producer for an inline xRegistry document."""
    _, producer_file = _generate_python_entrypoint_from_document(document, "kafkaproducer", "producer.py")
    return open(producer_file, encoding="utf-8").read()


def _generate_mqtt_client_src_from_document(document):
    """Generate the Python MQTT client for an inline xRegistry document."""
    _, client_file = _generate_python_entrypoint_from_document(document, "mqttclient", "client.py")
    return open(client_file, encoding="utf-8").read()


def _load_generated_mqtt_client_module_from_document(document, template_args=None):
    """Load a generated MQTT client module and return the first concrete client class."""
    import glob
    import types
    import uuid

    tmpdirname, client_file = _generate_python_entrypoint_from_document(
        document, "mqttclient", "client.py", template_args=template_args,
    )
    import_paths = sorted(
        path
        for path in glob.glob(os.path.join(tmpdirname, "**", "src"), recursive=True)
        if os.path.isdir(path)
    )
    if not import_paths:
        import_paths = sorted(
            path
            for path in glob.glob(os.path.join(tmpdirname, "*"))
            if os.path.isdir(path)
        )
    client_src = open(client_file, encoding="utf-8").read()
    stubbed_modules = {}
    data_module_match = re.search(r"^import ([A-Za-z0-9_]+_data)$", client_src, re.MULTILINE)
    if data_module_match:
        module_name = data_module_match.group(1)
        stub_module = types.ModuleType(module_name)
        imported_names = re.findall(rf"^from {re.escape(module_name)} import ([A-Za-z0-9_, ]+)$", client_src, re.MULTILINE)
        for import_group in imported_names:
            for name in [part.strip() for part in import_group.split(",") if part.strip()]:
                setattr(stub_module, name, type(name, (), {}))
        stubbed_modules[module_name] = sys.modules.get(module_name)
        sys.modules[module_name] = stub_module
    old_sys_path = sys.path[:]
    try:
        for extra_path in reversed(import_paths):
            sys.path.insert(0, extra_path)
        module = types.ModuleType(f"generated_{uuid.uuid4().hex}")
        module.__file__ = client_file
        sys.modules[module.__name__] = module
        exec(compile("from __future__ import annotations\n" + client_src, client_file, "exec"), module.__dict__)
    finally:
        sys.path[:] = old_sys_path
        for module_name, previous_module in stubbed_modules.items():
            if previous_module is None:
                sys.modules.pop(module_name, None)
            else:
                sys.modules[module_name] = previous_module
    client_classes = [
        candidate
        for candidate in vars(module).values()
        if isinstance(candidate, type)
        and candidate.__name__.endswith("MqttClient")
        and candidate.__name__ != "_ClientBase"
    ]
    assert client_classes, f"no generated MQTT client class found in {client_file}"
    return module, client_classes[0]


def _generate_eh_producer_src_from_document(document):
    """Generate the Python Event Hubs producer for an inline xRegistry document."""
    _, producer_file = _generate_python_entrypoint_from_document(document, "ehproducer", "producer.py")
    return open(producer_file, encoding="utf-8").read()


def _generate_sb_producer_src_from_document(document):
    """Generate the Python Service Bus producer for an inline xRegistry document."""
    _, producer_file = _generate_python_entrypoint_from_document(document, "sbproducer", "producer.py")
    return open(producer_file, encoding="utf-8").read()


def _load_generated_python_module_from_document(document, style, entrypoint_name):
    """Load the generated CloudEvents time normalizer from emitted source."""
    import ast
    import types

    _, entrypoint_file = _generate_python_entrypoint_from_document(document, style, entrypoint_name)
    entrypoint_src = open(entrypoint_file, encoding="utf-8").read()
    parsed = ast.parse(entrypoint_src, filename=entrypoint_file)
    selected_nodes = []
    for node in parsed.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "_RFC3339_TIMESTAMP_PATTERN"
            for target in node.targets
        ):
            selected_nodes.append(node)
        elif isinstance(node, ast.FunctionDef) and node.name in {
            "_normalize_cloudevents_time",
            "_resolve_cloudevents_time",
        }:
            selected_nodes.append(node)
    helper_module = ast.Module(
        body=[
            ast.Import(names=[ast.alias(name="re")]),
            ast.Import(names=[ast.alias(name="typing")]),
            ast.ImportFrom(module="datetime", names=[ast.alias(name="datetime"), ast.alias(name="timezone")], level=0),
            *selected_nodes,
        ],
        type_ignores=[],
    )
    ast.fix_missing_locations(helper_module)
    namespace = {}
    exec(compile(helper_module, entrypoint_file, "exec"), namespace)
    return types.SimpleNamespace(**namespace)


def _generate_mqtt_client_src(xreg_relpath="test/xreg/lightbulb.xreg.json"):
    """Generate the Python MQTT client for the given fixture and return the
    contents of the generated client.py as a string.
    """
    import glob
    tmpdirname = tempfile.mkdtemp()
    _generate_with_template_args(
        os.path.join(project_root, xreg_relpath.replace('/', os.sep)),
        tmpdirname,
        "test_mqtt_introspect",
        "mqttclient",
        [],
    )
    client_files = glob.glob(os.path.join(tmpdirname, "**", "client.py"), recursive=True)
    assert client_files, "no client.py emitted under " + tmpdirname
    return open(client_files[0], encoding="utf-8").read()


# ---------------------------------------------------------------------------
# Wire-format regression tests for the Python producer/client templates.
#
# These guard against two specific regressions reported in production:
#   1. The CloudEvents AMQP Protocol Binding v1.0.2 §3.1 mandates
#      ``cloudEvents:`` as the application-properties prefix for CE
#      attributes. The cloudevents-sdk's ``to_binary`` emits HTTP-style
#      ``ce-`` headers; the producer MUST translate them. Assigning the
#      raw dict to ``amqp_msg.properties`` produces wire-noncompliant
#      messages that no CE-AMQP consumer will recognize.
#   2. Generated Python dataclasses MUST return ``bytes`` from
#      ``to_byte_array("application/json")``. Transports still defensively
#      coerce ``str`` payloads because older generated code, or upstream
#      regressions, would otherwise land on the wire double-encoded.
# ---------------------------------------------------------------------------


def test_kafkaproducer_sample_uses_package_root_imports_and_valid_connection_string_alias():
    """Kafka producer samples must import data types from the package root."""
    projectname, sample_file, sample_src, src_dirs = _generate_python_sample(
        "test/xreg/lightbulb.xreg.json",
        "kafkaproducer",
        "test_kafka_sample",
    )
    assert "parser.add_argument('-c', '--connection-string'" in sample_src
    assert f"from {projectname}_data import " in sample_src
    assert f"from {projectname}_data." not in sample_src
    _load_generated_python_module_from_path(sample_file, extra_paths=src_dirs)


def test_kafkaconsumer_sample_uses_package_root_imports():
    """Kafka consumer samples must import data types from the package root."""
    projectname, sample_file, sample_src, src_dirs = _generate_python_sample(
        "test/xreg/lightbulb.xreg.json",
        "kafkaconsumer",
        "test_kafka_consumer_sample",
    )
    assert f"from {projectname}_data import " in sample_src
    assert f"from {projectname}_data." not in sample_src
    _load_generated_python_module_from_path(sample_file, extra_paths=src_dirs)


def test_kafkaproducer_jstruct_sample_uses_package_root_imports():
    """Kafka producer samples must use package-root imports for JsonStructure data."""
    projectname, sample_file, sample_src, src_dirs = _generate_python_sample(
        "test/xreg/inkjet-jstruct.xreg.json",
        "kafkaproducer",
        "test_kafka_jstruct_sample",
    )
    assert f"from {projectname}_data import " in sample_src
    assert f"from {projectname}_data." not in sample_src
    _load_generated_python_module_from_path(sample_file, extra_paths=src_dirs)


@pytest.mark.parametrize("xreg_relpath", [
    "test/xreg/lightbulb.xreg.json",
    "test/xreg/inkjet-jstruct.xreg.json",
])
def test_generated_python_data_to_byte_array_returns_bytes_for_json(xreg_relpath):
    """Generated Python data classes must emit bytes for JSON payloads."""
    instance = _create_generated_python_data_instance(xreg_relpath)
    payload = instance.to_byte_array("application/json")
    assert isinstance(payload, bytes)


def _build_transport_test_module_document():
    return {
        "messagegroups": {
            "Example.Transport": {
                "messages": {
                    "Example.TrafficFlowMeasurement": {
                        "name": "TrafficFlowMeasurement",
                        "envelope": "CloudEvents/1.0",
                        "envelopemetadata": {
                            "type": {"value": "Example.TrafficFlowMeasurement"},
                            "source": {"value": "urn:test:traffic"}
                        },
                        "dataschemaformat": "JSONStructure/draft-02",
                        "dataschemauri": "#/schemagroups/Example.Transport/schemas/Example.TrafficFlowMeasurement",
                    },
                    "Example.RoadEvent": {
                        "name": "RoadEvent",
                        "envelope": "CloudEvents/1.0",
                        "envelopemetadata": {
                            "type": {"value": "Example.RoadEvent"},
                            "source": {"value": "urn:test:road"}
                        },
                        "dataschemaformat": "JSONStructure/draft-02",
                        "dataschemauri": "#/schemagroups/Example.Transport/schemas/Example.RoadEvent",
                    },
                }
            }
        },
        "schemagroups": {
            "Example.Transport": {
                "schemas": {
                    "Example.TrafficFlowMeasurement": {
                        "format": "JSONStructure/draft-02",
                        "defaultversionid": "1",
                        "versions": {
                            "1": {
                                "format": "JSONStructure/draft-02",
                                "schema": {
                                    "$schema": "https://json-structure.org/meta/core/v0/#",
                                    "name": "TrafficFlowMeasurement",
                                    "type": "object",
                                    "properties": {
                                        "speed": {"type": "number"}
                                    },
                                },
                            }
                        },
                    },
                    "Example.RoadEvent": {
                        "format": "JSONStructure/draft-02",
                        "defaultversionid": "1",
                        "versions": {
                            "1": {
                                "format": "JSONStructure/draft-02",
                                "schema": {
                                    "$schema": "https://json-structure.org/meta/core/v0/#",
                                    "name": "RoadEvent",
                                    "type": "object",
                                    "properties": {
                                        "description": {"type": "string"}
                                    },
                                },
                            }
                        },
                    },
                },
            }
        }
    }


@pytest.mark.parametrize(("style", "test_entrypoint"), [
    ("kafkaproducer", "test_producer.py"),
    ("mqttclient", "test_client.py"),
    ("amqpproducer", "test_producer.py"),
])
def test_python_transport_tests_import_existing_top_level_data_test_modules(style, test_entrypoint):
    """Transport tests must import the generated data test modules that exist."""
    import ast
    import glob

    tmpdirname, projectname = _generate_python_project_from_document(
        _build_transport_test_module_document(),
        style,
        f"test_issue366_{style}",
    )
    transport_test_files = glob.glob(os.path.join(tmpdirname, "**", test_entrypoint), recursive=True)
    assert transport_test_files, f"no {test_entrypoint} emitted under {tmpdirname}"
    transport_test_src = open(transport_test_files[0], encoding="utf-8").read()
    transport_test_ast = ast.parse(transport_test_src, filename=transport_test_files[0])
    imported_test_modules = {
        node.module.split(".")[-1]
        for node in ast.walk(transport_test_ast)
        if isinstance(node, ast.ImportFrom)
        and node.module
        and any(alias.name.startswith("Test_") for alias in node.names)
    }
    data_test_modules = {
        os.path.splitext(os.path.basename(path))[0]
        for path in glob.glob(
            os.path.join(tmpdirname, "**", f"{projectname}_data", "tests", "test_*.py"),
            recursive=True,
        )
    }

    assert {"test_trafficflowmeasurement", "test_roadevent"} <= imported_test_modules
    assert imported_test_modules <= data_test_modules
    assert f"test_{projectname}_data_trafficflowmeasurement" not in imported_test_modules
    assert f"test_{projectname}_data_roadevent" not in imported_test_modules


def _build_kafka_time_document():
    return {
        "messagegroups": {
            "Example.Kafka": {
                "envelope": "CloudEvents/1.0",
                "messages": {
                    "Example.Event": {
                        "envelope": "CloudEvents/1.0",
                        "envelopemetadata": {
                            "type": {"value": "Example.Event"},
                            "source": {"value": "urn:test"},
                            "time": {"type": "uritemplate", "value": "{event_time}"},
                            "datacontenttype": {"value": "application/json"},
                        },
                        "dataschemaformat": "JsonSchema/draft-07",
                        "dataschema": {
                            "type": "object",
                            "properties": {"value": {"type": "string"}},
                        },
                    }
                }
            }
        }
    }


def _build_amqp_time_document():
    return {
        "messagegroups": {
            "Example.Amqp": {
                "envelope": "CloudEvents/1.0",
                "protocol": "AMQP/1.0",
                "messages": {
                    "Example.Event": {
                        "envelope": "CloudEvents/1.0",
                        "protocol": "AMQP/1.0",
                        "envelopemetadata": {
                            "type": {"value": "Example.Event"},
                            "source": {"type": "uritemplate", "value": "{feedurl}"},
                            "subject": {"type": "uritemplate", "value": "{spacecraft}"},
                            "time": {"type": "uritemplate", "value": "{time_tag}"},
                            "datacontenttype": {"value": "application/json"}
                        },
                        "dataschemaformat": "JsonSchema/draft-07",
                        "dataschema": {
                            "type": "object",
                            "properties": {"value": {"type": "string"}}
                        }
                    }
                }
            }
        }
    }


def _build_mqtt_time_document():
    return {
        "messagegroups": {
            "Example.Mqtt": {
                "envelope": "CloudEvents/1.0",
                "protocol": "MQTT/5.0",
                "messages": {
                    "Example.Event": {
                        "envelope": "CloudEvents/1.0",
                        "protocol": "MQTT/5.0",
                        "envelopemetadata": {
                            "type": {"value": "Example.Event"},
                            "source": {"value": "urn:test"},
                            "time": {"type": "uritemplate", "value": "{event_time}"},
                            "datacontenttype": {"value": "application/json"},
                        },
                        "protocoloptions": {
                            "topic_name": "example/events"
                        },
                        "dataschemaformat": "JsonSchema/draft-07",
                        "dataschema": {
                            "type": "object",
                            "properties": {"value": {"type": "string"}},
                        },
                    }
                }
            }
        }
    }
  

class _DelayedMqttConnectFakeClient:
    """Minimal fake paho client used to exercise generated async connect behavior."""

    def __init__(self, loop, outcome="success", callback_style="v1", delay=0.01):
        self.loop = loop
        self.outcome = outcome
        self.callback_style = callback_style
        self.delay = delay
        self.on_connect = None
        self.on_disconnect = None
        self.on_message = None
        self.connect_calls = []
        self.loop_start_calls = 0
        self.loop_stop_calls = 0
        self.disconnect_calls = 0
        self.authenticated = False
        self.connect_properties = None

    def connect(self, broker, port, keepalive, properties=None):
        self.connect_calls.append((broker, port, keepalive))
        self.connect_properties = properties
        if self.outcome == "sync-error":
            raise OSError("socket setup failed")
        if self.outcome == "success":
            self.loop.call_later(self.delay, self._emit_connect, 0)
        elif self.outcome == "connect-failure":
            self.loop.call_later(self.delay, self._emit_connect, 5)
        elif self.outcome == "disconnect-failure":
            self.loop.call_later(self.delay, self._emit_disconnect, 7)
        return 0

    def loop_start(self):
        self.loop_start_calls += 1

    def loop_stop(self):
        self.loop_stop_calls += 1

    def disconnect(self):
        self.disconnect_calls += 1

    def subscribe(self, *args, **kwargs):
        return (0, 1)

    def unsubscribe(self, *args, **kwargs):
        return (0,)

    def publish(self, *args, **kwargs):
        return None

    def _emit_connect(self, reason_code):
        self.authenticated = reason_code == 0
        assert self.on_connect is not None
        if self.callback_style == "v2":
            self.on_connect(self, None, object(), reason_code, None)
            return
        self.on_connect(self, None, {}, reason_code)

    def _emit_disconnect(self, reason_code):
        assert self.on_disconnect is not None
        if self.callback_style == "v2":
            self.on_disconnect(self, None, object(), reason_code, None)
            return
        self.on_disconnect(self, None, reason_code)


def _build_eh_time_document():
    return {
        "messagegroups": {
            "Example.Eh": {
                "envelope": "CloudEvents/1.0",
                "messages": {
                    "Example.Event": {
                        "envelope": "CloudEvents/1.0",
                        "envelopemetadata": {
                            "type": {"value": "Example.Event"},
                            "source": {"value": "urn:test"},
                            "time": {"type": "uritemplate", "value": "{time_tag}"},
                            "datacontenttype": {"value": "application/json"},
                        },
                        "dataschemaformat": "JsonSchema/draft-07",
                        "dataschema": {
                            "type": "object",
                            "properties": {"value": {"type": "string"}},
                        },
                    }
                }
            }
        }
    }

def _build_sb_time_document():
    return {
        "messagegroups": {
            "Example.Sb": {
                "envelope": "CloudEvents/1.0",
                "messages": {
                    "Example.Event": {
                        "envelope": "CloudEvents/1.0",
                        "envelopemetadata": {
                            "type": {"value": "Example.Event"},
                            "source": {"value": "urn:test"},
                            "time": {"type": "uritemplate", "value": "{time_tag}"},
                            "datacontenttype": {"value": "application/json"},
                        },
                        "dataschemaformat": "JsonSchema/draft-07",
                        "dataschema": {
                            "type": "object",
                            "properties": {"value": {"type": "string"}},
                        },
                    }
                }
            }
        }
    }


def _build_untyped_time_placeholder_document(document_builder):
    document = copy.deepcopy(document_builder())
    messagegroup = next(iter(document["messagegroups"].values()))
    message = next(iter(messagegroup["messages"].values()))
    message["envelopemetadata"]["time"] = {"value": "{event_time}"}
    return document


def test_amqpproducer_emits_cloudevents_prefix_not_ce_prefix():
    """CloudEvents AMQP §3.1: application-properties prefix MUST be
    ``cloudEvents:``. The legacy ``ce-`` HTTP-binding prefix MUST NOT
    appear in any property key the producer puts on the wire.
    """
    # Use the CloudEvents-enveloped fixture so the CE code paths are emitted.
    src = _generate_amqp_producer_src("test/xreg/lightbulb.xreg.json")
    assert "cloudEvents:" in src, (
        "producer.py must use the CloudEvents AMQP §3.1 'cloudEvents:' "
        "prefix when mapping CE attributes onto application-properties"
    )
    assert "_ce_headers_to_amqp_properties" in src, (
        "producer.py must translate cloudevents-sdk 'ce-' HTTP headers "
        "into AMQP 'cloudEvents:' application-properties via a helper"
    )
    # Raw assignment of the cloudevents-sdk headers dict is the bug.
    assert "amqp_msg.properties = headers" not in src, (
        "producer.py must not assign the raw cloudevents-sdk headers "
        "dict (which has 'ce-' prefixes) to amqp_msg.properties"
    )


def test_kafkaproducer_time_uritemplate_is_normalized_before_cloudevent_creation():
    """Kafka producer must expose `_time` while still accepting legacy time placeholders."""
    import ast
    import base64
    import glob
    from cloudevents.http import CloudEvent
    from cloudevents.kafka import KafkaMessage, from_binary, to_binary, to_structured

    src = _generate_kafka_producer_src_from_document(_build_kafka_time_document())
    assert "def _resolve_cloudevents_time(" in src
    assert "def __binary_data_marshaller(data: typing.Any) -> bytes:" in src
    assert 'payload = data.to_byte_array("application/json")' in src
    assert "if isinstance(payload, str):" in src
    assert "payload = payload.encode('utf-8')" in src
    assert "_time: typing.Optional[typing.Union[str, datetime]] = None" in src
    assert "_event_time: typing.Optional[str] = None" in src
    assert '"{event_time}".format(event_time=_event_time)' in src
    assert 'attributes["time"] = _resolve_cloudevents_time(_time, attributes.get("time"))' in src
    assert "data_marshaller=lambda x: self.__binary_data_marshaller(x)" in src

    parsed = ast.parse(src)
    producer_class = next(
        node
        for node in parsed.body
        if isinstance(node, ast.ClassDef) and node.name.endswith("KafkaEventProducer")
    )
    marshaller_method = next(
        node
        for node in producer_class.body
        if isinstance(node, ast.FunctionDef) and node.name == "__binary_data_marshaller"
    )
    helper_module = ast.Module(
        body=[
            ast.Import(names=[ast.alias(name="typing")]),
            ast.ClassDef(
                name="GeneratedProducer",
                bases=[],
                keywords=[],
                body=[marshaller_method],
                decorator_list=[],
            ),
        ],
        type_ignores=[],
    )
    ast.fix_missing_locations(helper_module)
    namespace = {}
    exec(compile(helper_module, "<generated kafka marshaller>", "exec"), namespace)
    marshaller = namespace["GeneratedProducer"]._GeneratedProducer__binary_data_marshaller

    payload = b"\x00\xffavro"
    assert marshaller(payload) == payload
    attributes = {
        "specversion": "1.0",
        "id": "test-id",
        "source": "urn:test",
        "type": "Example.Event",
        "datacontenttype": "avro/binary",
    }
    event = CloudEvent.create(attributes, payload)
    structured = to_structured(event, data_marshaller=marshaller)
    envelope = json.loads(structured.value)
    assert envelope["data_base64"] == base64.b64encode(payload).decode("ascii")
    binary = to_binary(event, data_marshaller=marshaller)
    assert binary.value == payload
    assert binary.headers["content-type"] == b"avro/binary"
    parsed = from_binary(
        KafkaMessage(headers=binary.headers, key=binary.key, value=binary.value),
        data_unmarshaller=lambda data: data,
    )
    assert parsed.data == payload

    generated_dir, _ = _generate_python_project_from_document(
        _build_kafka_time_document(),
        "kafkaproducer",
        "test_kafka_binary_parser",
    )
    generated_tests = glob.glob(
        os.path.join(generated_dir, "**", "test_producer.py"),
        recursive=True,
    )
    assert generated_tests
    generated_test_src = open(generated_tests[0], encoding="utf-8").read()
    assert "from_binary(message, data_unmarshaller=lambda data: data)" in generated_test_src


@pytest.mark.parametrize("style", ["kafkaproducer", "amqpproducer"])
def test_python_producer_inherited_avro_content_type(style):
    """Inherited media types select the serializer, not the Avro schema format."""
    import base64
    import glob
    import inspect
    import io
    import py_compile
    import avro.io
    from unittest.mock import Mock

    avro_type = "application/vnd.apache.org.avro+avro"
    base = {
        "messageid": "Example.Post",
        "envelope": "CloudEvents/1.0",
        "envelopemetadata": {
            "type": {"value": "Example.Post"},
            "source": {"value": "urn:test"},
            "subject": {"value": "post"},
            "datacontenttype": {"value": "application/json"},
        },
        "dataschemaformat": "Avro/1.11.1",
        "dataschemauri": "#/schemagroups/Example/schemas/Example.Post",
    }
    document = {"messagegroups": {
        "Base": {"messages": {"Example.Post": base}},
        "Avro": {"messages": {"Example.Post": {
            "basemessage": "/messagegroups/Base/messages/Example.Post",
            "envelopemetadata": {"datacontenttype": {"value": avro_type}},
        }}},
        "Inherited": {"messages": {"Example.Post": {
            "basemessage": "/messagegroups/Avro/messages/Example.Post",
        }}},
    }}
    document["schemagroups"] = {"Example": {"schemas": {"Example.Post": {
        "format": "Avro/1.11.1",
        "versions": {"1": {
            "format": "Avro/1.11.1",
            "schema": {
                "type": "record",
                "name": "Post",
                "namespace": "Example",
                "fields": [{"name": "text", "type": "string"}],
            },
        }},
    }}}}
    directory, producer_file = _generate_python_entrypoint_from_document(
        document, style, "producer.py")
    for path in glob.glob(os.path.join(directory, "**", "*.py"), recursive=True):
        py_compile.compile(path, doraise=True)
    if style == "amqpproducer":
        import ast
        with open(producer_file, encoding="utf-8") as handle:
            tree = ast.parse(handle.read())
        defaults = {}
        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                for method in node.body:
                    if isinstance(method, ast.FunctionDef) and method.name == "send_post":
                        arguments = method.args.args[-len(method.args.defaults):]
                        defaults[node.name] = dict(zip(
                            [arg.arg for arg in arguments], method.args.defaults))["content_type"].value
        assert defaults["BaseProducer"] == "application/json"
        assert defaults["AvroProducer"] == avro_type
        assert defaults["InheritedProducer"] == avro_type
        return

    paths = glob.glob(os.path.join(directory, "**", "src"), recursive=True)
    module = _load_generated_python_module_from_path(producer_file, extra_paths=paths)
    data = module.Post(text="hello")
    for group, default_type in [("Base", "application/json"), ("Avro", avro_type),
                                ("Inherited", avro_type)]:
        producer_class = getattr(module, f"{group}EventProducer")
        assert inspect.signature(producer_class.send_example_post).parameters[
            "content_type"].default == default_type
        for mode in ("binary", "structured", None):
            for override in (
                None, "application/json", avro_type, "avro/binary",
                "application/vnd.apache.avro+avro", avro_type + "; charset=binary",
                "application/json; charset=utf-8",
            ):
                recording = Mock()
                mode_kwargs = {"content_mode": mode} if mode is not None else {}
                producer = producer_class(recording, "posts", **mode_kwargs)
                kwargs = {"content_type": override} if override else {}
                producer.send_example_post(data=data, flush_producer=False, **kwargs)
                sent = recording.produce.call_args.kwargs
                content_type = override or default_type
                media_type = content_type.split(";", 1)[0].strip().lower()
                is_json = media_type.endswith("/json") or media_type.endswith("+json")
                if mode == "binary":
                    assert sent["headers"]["content-type"] == content_type.encode("utf-8")
                    payload = sent["value"]
                else:
                    assert sent["headers"]["content-type"] == b"application/cloudevents+json"
                    event = json.loads(sent["value"])
                    assert event["datacontenttype"] == content_type
                    if is_json:
                        assert event["data"] == {"text": "hello"}
                        assert "data_base64" not in event
                        continue
                    payload = base64.b64decode(event["data_base64"])
                    assert "data" not in event
                if is_json:
                    assert json.loads(payload)["text"] == "hello"
                else:
                    stream = io.BytesIO(payload)
                    assert avro.io.DatumReader(data.AvroType).read(
                        avro.io.BinaryDecoder(stream)) == {"text": "hello"}
                    assert stream.tell() == len(payload)


@pytest.mark.parametrize("content_type", [
    "application/problem+json", "application/problem+json; charset=utf-8",
])
def test_kafkaproducer_untyped_structured_json_media_types(content_type):
    import glob
    from unittest.mock import Mock

    document = _build_kafka_time_document()
    message = document["messagegroups"]["Example.Kafka"]["messages"]["Example.Event"]
    del message["dataschema"]
    del message["dataschemaformat"]
    directory, entrypoint = _generate_python_entrypoint_from_document(
        document, "kafkaproducer", "producer.py",
    )
    module = _load_generated_python_module_from_path(
        entrypoint, extra_paths=glob.glob(os.path.join(directory, "**", "src"), recursive=True),
    )
    recording = Mock()
    producer = module.ExampleKafkaEventProducer(recording, "events")
    producer.send_example_event(
        data={"value": "hello"}, _event_time="2026-01-02T03:04:05Z",
        content_type=content_type, flush_producer=False,
    )
    sent = recording.produce.call_args.kwargs
    assert sent["headers"]["content-type"] == b"application/cloudevents+json"
    envelope = json.loads(sent["value"])
    assert envelope["datacontenttype"] == content_type
    assert envelope["data"] == {"value": "hello"}
    assert "data_base64" not in envelope


def _build_amqp_method_names_document(entries):
    import copy

    document = _build_kafka_time_document()
    group = document["messagegroups"].pop("Example.Kafka")
    document["messagegroups"]["Example.Amqp"] = group
    group["protocol"] = "AMQP/1.0"
    base = group["messages"]["Example.Event"]
    base["envelopemetadata"].pop("time")
    base["envelopemetadata"]["subject"] = {"type": "uritemplate", "value": "{entity_id}"}
    schema = base.pop("dataschema")
    schema["properties"]["entity_id"] = {"type": "string"}
    base["dataschemauri"] = "#/schemagroups/Example/schemas/Payload"
    document["schemagroups"] = {"Example": {"schemas": {"Payload": {
        "defaultversionid": "1",
        "versions": {"1": {"format": "JsonSchema/draft-07", "schema": schema}},
    }}}}
    group["messages"] = {}
    for message_id, name, *_ in entries:
        message = copy.deepcopy(base)
        message["envelopemetadata"]["type"]["value"] = message_id
        if name is not None:
            message["name"] = name
        group["messages"][message_id] = message
    return document


@pytest.mark.parametrize("entries", [
    [("Example.First.amqp", "First", "first"), ("Example.Second.amqp", "Second", "second")],
    [("Example.First.amqp", None, "example_first_amqp"), ("Example.Second.amqp", None, "example_second_amqp")],
    [("North.First.amqp", "Event", "north_first_amqp"), ("South.First.amqp", "Event", "south_first_amqp")],
    [("Example.First", "RenamedFirst", "first"), ("Example.Second", "RenamedSecond", "second")],
    [("Example.First.amqp", "First", "amqp")],
    [("Example.First", "Plain", "plain"), ("Example.FirstBatch", "BatchEvent", "batch_event")],
    [("Example.First.amqp", "Existing", "example_first_amqp"), ("Example.Second.amqp", "Second", "second"),
     ("Example.Existing", "RenamedExisting", "existing")],
    [("Example.First.amqp", "Shared", "example_first_amqp"), ("Example.Second.amqp", "Shared", "example_second_amqp"),
     ("Example.Third.amqp", "ExampleFirstAmqp", "example_third_amqp")],
], ids=["declared-names", "qualified-ids", "duplicate-names", "legacy-names", "legacy-singleton",
        "single-batch-collision", "reserved-legacy-name", "cascading-fallback"])
@pytest.mark.parametrize("mode", ["binary", "structured"])
def test_amqpproducer_resolves_method_collisions_on_wire(entries, mode, monkeypatch):
    import ast
    import base64
    import glob
    import py_compile
    from collections import Counter
    from unittest.mock import Mock, patch
    from proton import Message

    original_glob = glob.glob

    def tests_first(pattern, *args, **kwargs):
        return sorted(
            original_glob(pattern, *args, **kwargs),
            key=lambda path: not os.path.basename(path).startswith("test_"),
        )

    monkeypatch.setattr(glob, "glob", tests_first)
    document = _build_amqp_method_names_document(entries)
    directory, producer_file = _generate_python_entrypoint_from_document(
        document, "amqpproducer", "producer.py",
    )
    with open(producer_file, encoding="utf-8") as source:
        tree = ast.parse(source.read())
    producer_class_ast = next(
        node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == "ExampleAmqpProducer"
    )
    methods = Counter(
        node.name for node in producer_class_ast.body
        if isinstance(node, ast.FunctionDef) and node.name.startswith("send_")
    )
    expected = {f"send_{stem}{suffix}" for _, _, stem in entries for suffix in ("", "_batch")}
    assert set(methods) == expected
    assert all(count == 1 for count in methods.values()), methods
    for path in glob.glob(os.path.join(directory, "**", "*.py"), recursive=True):
        py_compile.compile(path, doraise=True)
    module = _load_generated_python_module_from_path(
        producer_file, extra_paths=glob.glob(os.path.join(directory, "**", "src"), recursive=True),
    )
    producer_class = module.ExampleAmqpProducer
    with patch.object(producer_class, "_init_blocking_sender"):
        producer = producer_class(
            "localhost", "events", content_mode=mode, format_type="application/cloudevents+json",
        )
    producer._send_via_blocking_sender = Mock()
    for message_id, _, stem in entries:
        method = getattr(producer, f"send_{stem}")
        data = method.__annotations__["data"](value=message_id, entity_id="entity-1")
        producer._send_via_blocking_sender.reset_mock()
        method(data=data, _entity_id=data.entity_id)
        getattr(producer, f"send_{stem}_batch")(data_array=[data], _entity_id=data.entity_id)
        assert producer._send_via_blocking_sender.call_count == 2
        for call in producer._send_via_blocking_sender.call_args_list:
            received = Message()
            received.decode(call.args[0].encode())
            if mode == "binary":
                event_type = received.properties["cloudEvents:type"]
                subject = received.properties["cloudEvents:subject"]
                payload = json.loads(bytes(received.body))
            else:
                envelope = json.loads(bytes(received.body))
                event_type = envelope["type"]
                subject = envelope["subject"]
                payload = json.loads(base64.b64decode(envelope["data_base64"]))
            assert event_type == message_id
            assert subject == "entity-1"
            assert payload == {"value": message_id, "entity_id": "entity-1"}
    with open(os.path.join(directory, "README.md"), encoding="utf-8") as readme:
        documentation = readme.read()
    for _, _, stem in entries:
        assert f"send_{stem}()" in documentation
        assert f"send_{stem}_batch()" in documentation


@pytest.mark.parametrize("entries", [
    [("Example.First-Thing.amqp", "Event"), ("Example.First_Thing.amqp", "Event")],
    [("Example.First.amqp", "Event"), ("Example.Second.amqp", "Event"), ("example_first_amqp", "Other")],
])
def test_amqpproducer_rejects_unresolvable_method_collisions(entries, tmp_path, capsys, caplog):
    document = _build_amqp_method_names_document(entries)
    manifest = tmp_path / "catalog.xreg.json"
    manifest.write_text(json.dumps(document), encoding="utf-8")
    with pytest.raises(AssertionError):
        _generate_with_template_args(
            str(manifest), str(tmp_path / "out"), "test_invalid_amqp_names", "amqpproducer", [],
        )
    captured = capsys.readouterr()
    assert "AMQP method names collide after normalization" in captured.out + captured.err + caplog.text


def test_amqpproducer_versioned_dataschema_on_wire():
    import glob
    import py_compile
    from unittest.mock import Mock, patch
    from proton import Message

    document = _build_kafka_time_document()
    message = document["messagegroups"]["Example.Kafka"]["messages"]["Example.Event"]
    schema = message.pop("dataschema")
    message["envelopemetadata"].pop("time")
    message["dataschemauri"] = "#/schemagroups/Example/schemas/Event"
    document["schemagroups"] = {
        "Example": {"schemas": {"Event": {
            "defaultversionid": "stable",
            "versions": {
                "stable": {"versionid": "stable", "format": "JsonSchema/draft-07", "schema": schema},
                "zzz": {"versionid": "zzz", "format": "JsonSchema/draft-07", "schema": schema},
            },
        }}},
    }
    document["messagegroups"]["Derived"] = {"messages": {"Example.Event": {
        "basemessageuri": "#/messagegroups/Example.Kafka/messages/Example.Event",
    }}}
    document["messagegroups"]["Override"] = {"messages": {"Example.Event": {
        "basemessageuri": "#/messagegroups/Example.Kafka/messages/Example.Event",
        "envelopemetadata": {"dataschema": {
            "type": "uri", "value": "https://registered.example/avro/versions/17"}},
    }}}
    document["messagegroups"]["Pinned"] = {"messages": {"Example.Event": {
        "basemessageuri": "#/messagegroups/Example.Kafka/messages/Example.Event",
        "dataschemauri": "#/schemagroups/Example/schemas/Event/versions/zzz",
    }}}
    directory, producer_file = _generate_python_entrypoint_from_document(
        document, "amqpproducer", "producer.py")
    for path in glob.glob(os.path.join(directory, "**", "*.py"), recursive=True):
        py_compile.compile(path, doraise=True)
    module = _load_generated_python_module_from_path(
        producer_file, extra_paths=glob.glob(os.path.join(directory, "**", "src"), recursive=True))
    classes = [
        value for value in vars(module).values()
        if isinstance(value, type) and hasattr(value, "send_event")
    ]
    assert len(classes) == 4
    for producer_class in classes:
        expected = ("https://registered.example/avro/versions/17"
                    if producer_class.__name__.startswith("Override") else
                    "xreg://./schemagroups/Example/schemas/Event/versions/zzz"
                    if producer_class.__name__.startswith("Pinned") else
                    "xreg://./schemagroups/Example/schemas/Event/versions/stable")
        for mode in ("binary", "structured"):
            with patch.object(producer_class, "_init_blocking_sender"):
                producer = producer_class(
                    "localhost", "events", content_mode=mode,
                    format_type="application/cloudevents+json")
            producer._send_via_blocking_sender = Mock()
            producer.send_event(data={"value": "hello"})
            sent = producer._send_via_blocking_sender.call_args.args[0]
            received = Message()
            received.decode(sent.encode())
            if mode == "binary":
                assert received.properties["cloudEvents:dataschema"] == expected
            else:
                assert json.loads(bytes(received.body))["dataschema"] == expected


@pytest.mark.parametrize("encoding", ["legacy", "percent"])
@pytest.mark.parametrize("mode", ["binary", "structured"])
@pytest.mark.parametrize("id_kind", ["template", "prefixed-template", "literal", "generated", "omitted"])
def test_amqpproducer_honors_inherited_id_on_encoded_message(encoding, mode, id_kind):
    import base64
    import glob
    import py_compile
    from urllib.parse import quote
    from uuid import UUID
    from unittest.mock import Mock, patch
    from proton import Message

    document = _build_kafka_time_document()
    message = document["messagegroups"]["Example.Kafka"]["messages"]["Example.Event"]
    message["envelopemetadata"].pop("time")
    message["dataschema"]["properties"]["ce_id"] = {"type": "string"}
    schema = message.pop("dataschema")
    message["dataschemauri"] = "#/schemagroups/Example/schemas/Event"
    document["schemagroups"] = {"Example": {"schemas": {"Event": {
        "defaultversionid": "1",
        "versions": {"1": {"format": "JsonSchema/draft-07", "schema": schema}},
    }}}}
    ce_id = "counter/observations%2F/123"
    literal_id = 'constant/id%2F{ce_id}\\path/"quoted"/\U0001f6b2'
    if id_kind in ("template", "prefixed-template"):
        message["envelopemetadata"]["id"] = {
            "type": "uritemplate",
            "value": "{ce_id}" if id_kind == "template" else "events/{ce_id}",
        }
    elif id_kind == "literal":
        message["envelopemetadata"]["id"] = {"type": "string", "value": literal_id}
    elif id_kind == "generated":
        message["envelopemetadata"]["id"] = {"type": "string"}
    document["messagegroups"]["Derived"] = {"messages": {"Example.Event": {
        "basemessageuri": "#/messagegroups/Example.Kafka/messages/Example.Event",
    }}}
    directory, entrypoint = _generate_python_entrypoint_from_document(
        document, "amqpproducer", "producer.py",
        template_args=[f"uri_template_encoding={encoding}"],
    )
    for path in glob.glob(os.path.join(directory, "**", "*.py"), recursive=True):
        py_compile.compile(path, doraise=True)
    module = _load_generated_python_module_from_path(
        entrypoint, extra_paths=glob.glob(os.path.join(directory, "**", "src"), recursive=True),
    )
    classes = [
        value for value in vars(module).values()
        if isinstance(value, type) and hasattr(value, "send_event")
    ]
    assert len(classes) == 2
    for producer_class in classes:
        with patch.object(producer_class, "_init_blocking_sender"):
            producer = producer_class(
                "localhost", "events", content_mode=mode,
                format_type="application/cloudevents+json",
            )
        producer._send_via_blocking_sender = Mock()
        data_type = producer_class.send_event.__annotations__["data"]
        data = data_type(value="hello", ce_id=ce_id)
        kwargs = {"_ce_id": data.ce_id} if id_kind in ("template", "prefixed-template") else {}
        producer.send_event(data=data, **kwargs)
        producer.send_event_batch(data_array=[data], **kwargs)
        assert producer._send_via_blocking_sender.call_count == 2
        for call in producer._send_via_blocking_sender.call_args_list:
            received = Message()
            received.decode(call.args[0].encode())
            if mode == "binary":
                actual_id = received.properties["cloudEvents:id"]
                payload = json.loads(bytes(received.body))
            else:
                envelope = json.loads(bytes(received.body))
                actual_id = envelope["id"]
                payload = json.loads(base64.b64decode(envelope["data_base64"]))
            assert payload["ce_id"] == ce_id
            if id_kind in ("template", "prefixed-template"):
                expected_id = quote(payload["ce_id"], safe="") if encoding == "percent" else payload["ce_id"]
                if id_kind == "prefixed-template":
                    expected_id = f"events/{expected_id}"
                assert actual_id == expected_id
            elif id_kind == "literal":
                assert actual_id == literal_id
            else:
                assert UUID(actual_id).version == 4
        if id_kind == "template":
            with pytest.raises(ValueError, match="CloudEvents 'id' must be a non-empty string"):
                producer.send_event(data=data, _ce_id="")
            assert producer._send_via_blocking_sender.call_count == 2


@pytest.mark.parametrize("id_type", ["string", "uritemplate"])
def test_amqpproducer_rejects_explicit_empty_id(id_type, tmp_path, capsys, caplog):
    document = _build_kafka_time_document()
    message = document["messagegroups"]["Example.Kafka"]["messages"]["Example.Event"]
    message["envelopemetadata"]["id"] = {"type": id_type, "value": ""}
    manifest = tmp_path / "catalog.xreg.json"
    manifest.write_text(json.dumps(document), encoding="utf-8")
    with pytest.raises(AssertionError):
        _generate_with_template_args(
            str(manifest), str(tmp_path / "out"), "test_invalid_amqp_id", "amqpproducer", [],
        )
    captured = capsys.readouterr()
    assert "CloudEvents 'id' value must be a non-empty string" in captured.out + captured.err + caplog.text


def test_kafkaproducer_exposes_resilient_flush_helper():
    """Regression for #430: the generated Kafka producer must expose a
    ``flush(timeout, retries, backoff_factor)`` helper that retries with
    exponential backoff and raises RuntimeError when messages remain unsent,
    so bridges no longer hand-roll flush-with-retry boilerplate around brokers
    that drop idle connections (Azure Event Hubs, Confluent Cloud, ...).
    """
    src = _generate_kafka_producer_src_from_document(_build_kafka_time_document())
    # Module must stay syntactically valid with the new method.
    compile(src, "<generated kafka producer.py>", "exec")
    assert "import time" in src
    assert (
        "def flush(self, timeout: float = 30, retries: int = 3, "
        "backoff_factor: float = 2.0) -> None:"
    ) in src
    # Retry loop with exponential backoff and a hard failure after exhaustion.
    assert "for attempt in range(1, retries + 1):" in src
    assert "remaining = self.producer.flush(timeout)" in src
    assert "time.sleep(backoff_factor ** attempt)" in src
    assert "raise RuntimeError(" in src
    assert "Kafka flush left" in src


def test_amqpproducer_body_is_bytes_with_inferred_true():
    """The AMQP body MUST be a binary section. The producer must coerce
    str payloads to bytes and instantiate ``Message`` with
    ``inferred=True`` so proton emits an AMQP binary section instead of
    an AMQP string section containing JSON.
    """
    # Use the CloudEvents-enveloped fixture so the CE binary/structured
    # branches are emitted alongside the non-CE form.
    src = _generate_amqp_producer_src("test/xreg/lightbulb.xreg.json")
    # _serialize_payload coerces str -> bytes.
    assert "payload.encode('utf-8')" in src or 'payload.encode("utf-8")' in src, (
        "producer.py _serialize_payload must coerce str payloads to bytes"
    )
    # CE-enveloped messages must use the CE binary + structured forms.
    assert "Message(body=body, inferred=True)" in src, (
        "CloudEvent binary-mode send must build Message with inferred=True"
    )
    assert "Message(body=msg_body, inferred=True)" in src, (
        "CloudEvent structured-mode send must build Message with inferred=True"
    )
    # Regression guards: the buggy forms must not reappear in CE paths.
    for bad in (
        "Message(body=body)\n",
        "Message(body=msg_body)\n",
    ):
        assert bad not in src, (
            "producer.py contains a Message(...) construction without "
            "inferred=True (would emit AMQP string section for bytes): "
            + bad.strip()
        )


def test_amqpproducer_non_cloudevent_body_is_bytes_with_inferred_true():
    """The non-CloudEvent AMQP path must also build ``Message`` with
    ``inferred=True`` so a bytes body becomes an AMQP binary section.
    """
    src = _generate_amqp_producer_src("test/xreg/lightbulb-amqp.xreg.json")
    assert "Message(body=byte_data, inferred=True)" in src, (
        "Non-CloudEvent send must build Message with inferred=True"
    )
    assert "Message(body=byte_data)\n" not in src, (
        "Non-CloudEvent send must not build Message without inferred=True"
    )


def test_amqpproducer_protocoloptions_application_properties_codegen():
    """AMQP protocoloptions.application_properties must become send
    parameters and qpid-proton application-properties.
    """
    src = _generate_amqp_producer_src("test/xreg/lightbulb-amqp.xreg.json")
    sig_start = src.index("def send_turned_on(")
    sig_end = src.index(") -> None:", sig_start)
    send_signature = src[sig_start:sig_end]
    batch_sig_start = src.index("def send_turned_on_batch(")
    batch_sig_end = src.index(") -> None:", batch_sig_start)
    batch_signature = src[batch_sig_start:batch_sig_end]
    assert send_signature.count("_tenantid: str") == 1
    assert send_signature.count("_deviceid: str") == 1
    assert batch_signature.count("_tenantid: str") == 1
    assert batch_signature.count("_deviceid: str") == 1
    assert 'amqp_msg.subject = "{tenantid}".format(tenantid=_tenantid)' in src
    assert 'app_properties["water_shortname"] = "{deviceid}".format(deviceid=_deviceid)' in src
    assert "_tenantid=_tenantid" in src
    assert "_deviceid=_deviceid" in src
    assert "amqp_msg.properties.update(app_properties)" in src


def test_amqpproducer_protocoloptions_message_annotations_codegen():
    """AMQP protocoloptions.message_annotations must become qpid-proton
    message annotations with AMQP symbol keys.
    """
    src = _generate_amqp_producer_src("test/xreg/lightbulb-amqp.xreg.json")
    sig_start = src.index("def send_turned_on(")
    sig_end = src.index(") -> None:", sig_start)
    send_signature = src[sig_start:sig_end]
    assert send_signature.count("_tenantid: str") == 1
    assert send_signature.count("_deviceid: str") == 1
    assert "from proton import Message, symbol" in src
    assert 'annotation_value = "{tenantid}-{deviceid}".format(tenantid=_tenantid, deviceid=_deviceid)' in src
    assert "annotation_value = str(annotation_value)[:128]" in src
    assert 'annotations[symbol("x-opt-partition-key")] = annotation_value' in src
    assert "amqp_msg.annotations.update(annotations)" in src


def test_amqpproducer_group_level_message_annotations_codegen():
    """AMQP producer must merge messagegroup-level message_annotations into
    CloudEvents messages and de-dupe placeholders already used by metadata.
    """
    src = _generate_amqp_producer_src_from_document({
        "messagegroups": {
            "Example.Amqp": {
                "envelope": "CloudEvents/1.0",
                "protocol": "AMQP/1.0",
                "protocoloptions": {
                    "message_annotations": {
                        "x-opt-partition-key": {
                            "type": "uritemplate",
                            "value": "{spacecraft}"
                        }
                    }
                },
                "messages": {
                    "Example.Event": {
                        "envelope": "CloudEvents/1.0",
                        "protocol": "AMQP/1.0",
                        "envelopemetadata": {
                            "type": {"value": "Example.Event"},
                            "source": {"type": "uritemplate", "value": "{feedurl}"},
                            "subject": {"type": "uritemplate", "value": "{spacecraft}"},
                            "datacontenttype": {"value": "application/json"}
                        },
                        "dataschemaformat": "JsonSchema/draft-07",
                        "dataschema": {
                            "type": "object",
                            "properties": {"value": {"type": "string"}}
                        }
                    }
                }
            }
        }
    })
    sig_start = src.index("def send_event(")
    sig_end = src.index(") -> None:", sig_start)
    send_signature = src[sig_start:sig_end]
    assert send_signature.count("_spacecraft: str") == 1
    assert 'annotation_value = "{spacecraft}".format(spacecraft=_spacecraft)' in src
    assert 'annotations[symbol("x-opt-partition-key")] = annotation_value' in src


def test_amqpproducer_time_uritemplate_sets_ce_and_creation_time():
    """AMQP producer must keep legacy time placeholders and project time to creation_time."""
    src = _generate_amqp_producer_src_from_document(_build_amqp_time_document())
    assert "_time: typing.Optional[typing.Union[str, datetime]] = None" in src
    assert "_time_tag: typing.Optional[str] = None" in src
    assert '"{time_tag}".format(time_tag=_time_tag)' in src
    assert 'attributes["time"] = _resolve_cloudevents_time(_time, attributes.get("time"))' in src
    assert "amqp_creation_time = self._coerce_amqp_timestamp(attributes.get('time'))" in src
    assert "amqp_msg.creation_time = amqp_creation_time" in src


def _build_amqp_protocol_option_time_document():
    """Manifest reproducing issue #466: a protocol-option uritemplate whose
    placeholder is literally named ``time``. That placeholder is emitted as a
    ``_time`` parameter, colliding with the reserved CloudEvents ``_time``
    override the AMQP producer always injects.
    """
    return {
        "messagegroups": {
            "Example.Amqp": {
                "envelope": "CloudEvents/1.0",
                "protocol": "AMQP/1.0",
                "messages": {
                    "Example.Event": {
                        "envelope": "CloudEvents/1.0",
                        "protocol": "AMQP/1.0",
                        "envelopemetadata": {
                            "type": {"value": "Example.Event"},
                            "source": {"type": "uritemplate", "value": "{feedurl}"},
                            "datacontenttype": {"value": "application/json"},
                        },
                        "protocoloptions": {
                            "properties": {
                                "subject": {
                                    "type": "uritemplate",
                                    "value": "jp.tepco.denkiyoho/{date}/{time}",
                                }
                            },
                            "message_annotations": {
                                "x-opt-partition-key": {
                                    "type": "uritemplate",
                                    "value": "jp.tepco.denkiyoho/{date}/{time}",
                                }
                            },
                        },
                        "dataschemaformat": "JsonSchema/draft-07",
                        "dataschema": {
                            "type": "object",
                            "properties": {"value": {"type": "string"}},
                        },
                    }
                }
            }
        }
    }


def test_amqpproducer_protocol_option_time_placeholder_does_not_collide_with_reserved_time():
    """Regression for #466: a protocol-option (or envelope) placeholder named
    ``time`` must not emit a second ``_time`` parameter. The duplicate argument
    made the generated module unimportable with
    ``SyntaxError: duplicate argument '_time' in function definition``.
    """
    src = _generate_amqp_producer_src_from_document(
        _build_amqp_protocol_option_time_document()
    )
    # The whole module must be syntactically valid. This is the exact failure
    # mode #466 reports: a duplicate ``_time`` arg (and the matching duplicate
    # keyword in the batch fan-out call) raises SyntaxError at import time.
    compile(src, "<generated amqp producer.py>", "exec")
    sig_start = src.index("def send_event(")
    sig_end = src.index(") -> None:", sig_start)
    send_signature = src[sig_start:sig_end]
    # Exactly one reserved CloudEvents time override -- no duplicate from {time}.
    assert send_signature.count("_time:") == 1
    # The non-reserved placeholder is still surfaced as a parameter.
    assert send_signature.count("_date: str") == 1
    # The {time} placeholder still resolves, binding to the reserved _time arg.
    assert "time=_time" in src


def _build_nontime_time_placeholder_document(document_builder):
    """Take a per-style time document and force a ``{time}`` placeholder into a
    non-time attribute (``source``). That placeholder would otherwise be emitted
    as a second ``_time`` parameter, colliding with the reserved CloudEvents
    ``_time`` override every producer injects (issue #466).
    """
    document = copy.deepcopy(document_builder())
    messagegroup = next(iter(document["messagegroups"].values()))
    message = next(iter(messagegroup["messages"].values()))
    message["envelopemetadata"]["source"] = {
        "type": "uritemplate",
        "value": "/feed/{date}/{time}",
    }
    return document


@pytest.mark.parametrize("source_builder,document_builder", [
    (_generate_kafka_producer_src_from_document, _build_kafka_time_document),
    (_generate_amqp_producer_src_from_document, _build_amqp_time_document),
    (_generate_eh_producer_src_from_document, _build_eh_time_document),
    (_generate_sb_producer_src_from_document, _build_sb_time_document),
])
def test_generated_py_nontime_time_placeholder_does_not_collide_with_reserved_time(source_builder, document_builder):
    """Regression for #466 across producer styles: a ``{time}`` placeholder in a
    non-time uritemplate attribute must not emit a second ``_time`` parameter.
    The duplicate argument made the generated module unimportable with
    ``SyntaxError: duplicate argument '_time' in function definition``.
    """
    src = source_builder(_build_nontime_time_placeholder_document(document_builder))
    # The whole module must be syntactically valid -- the exact #466 failure mode.
    compile(src, "<generated producer.py>", "exec")
    # The reserved CloudEvents time override is present (>=1: some styles emit a
    # batch fan-out method alongside the single send). compile() above already
    # guarantees no duplicate _time *within* any one signature.
    assert src.count("_time: typing.Optional[typing.Union[str, datetime]]") >= 1
    # The {time} placeholder must NOT be surfaced as its own ``_time`` parameter.
    assert "_time : str" not in src and "_time: str" not in src
    # The sibling {date} placeholder is still surfaced as a parameter.
    assert "_date" in src
    # The {time} placeholder still resolves, binding to the reserved _time arg.
    assert "time=_time" in re.sub(r"\s", "", src)


def _build_repeated_placeholder_document(document_builder):
    """Force the SAME uritemplate placeholder (``{dataset_id}``) into two
    different envelope attributes (``source`` and ``subject``). Each producer's
    send-method parameter loop iterates every uritemplate envelope attribute and
    historically emitted one parameter per placeholder *occurrence*, so a
    placeholder shared by two attributes produced a duplicate parameter -- making
    the generated module unimportable with
    ``SyntaxError: duplicate argument '_dataset_id' in function definition``
    (issue #471).
    """
    document = copy.deepcopy(document_builder())
    messagegroup = next(iter(document["messagegroups"].values()))
    message = next(iter(messagegroup["messages"].values()))
    message["envelopemetadata"]["source"] = {
        "type": "uritemplate",
        "value": "{base_url}/tabledap/{dataset_id}",
    }
    message["envelopemetadata"]["subject"] = {
        "type": "uritemplate",
        "value": "{erddap_id}/{dataset_id}",
    }
    return document


@pytest.mark.parametrize("source_builder,document_builder", [
    (_generate_kafka_producer_src_from_document, _build_kafka_time_document),
    (_generate_amqp_producer_src_from_document, _build_amqp_time_document),
    (_generate_eh_producer_src_from_document, _build_eh_time_document),
    (_generate_sb_producer_src_from_document, _build_sb_time_document),
])
def test_generated_py_repeated_placeholder_emits_param_once(source_builder, document_builder):
    """Regression for #471 across producer styles: a uritemplate placeholder that
    appears in two envelope attributes (``source`` and ``subject``) must be
    surfaced as a *single* method parameter. The duplicate parameter made the
    generated module unimportable with
    ``SyntaxError: duplicate argument '_dataset_id' in function definition`` (and,
    for the AMQP batch fan-out, ``SyntaxError: keyword argument repeated``).
    """
    src = source_builder(_build_repeated_placeholder_document(document_builder))
    # The whole module must be syntactically valid -- the exact #471 failure mode.
    # compile() raises on both the duplicate def-argument and the repeated kwarg.
    compile(src, "<generated producer.py>", "exec")
    # The shared placeholder and its siblings are still surfaced as parameters.
    assert "_dataset_id" in src
    assert "_base_url" in src and "_erddap_id" in src


def _build_amqp_map_key_differs_from_type_document():
    """Map key carries a transport infix ('.amqp.') but the CloudEvents type
    resolves to a transport-independent value -- reproducing #467.
    """
    return {
        "messagegroups": {
            "JP.TEPCO.Denkiyoho": {
                "envelope": "CloudEvents/1.0",
                "protocol": "AMQP/1.0",
                "messages": {
                    "JP.TEPCO.Denkiyoho.amqp.Info": {
                        "envelope": "CloudEvents/1.0",
                        "protocol": "AMQP/1.0",
                        "envelopemetadata": {
                            "type": {"value": "JP.TEPCO.Denkiyoho.Info"},
                            "source": {"value": "urn:test"},
                            "datacontenttype": {"value": "application/json"},
                        },
                        "dataschemaformat": "JsonSchema/draft-07",
                        "dataschema": {
                            "type": "object",
                            "properties": {"value": {"type": "string"}},
                        },
                    }
                }
            }
        }
    }


def test_amqpproducer_test_asserts_resolved_ce_type_not_map_key():
    """Regression for #467: the generated producer integration test must assert
    the CloudEvents ``type`` against the resolved ``envelopemetadata.type.value``,
    not the (possibly transport-infixed) ``messages`` map key.
    """
    _, test_file = _generate_python_entrypoint_from_document(
        _build_amqp_map_key_differs_from_type_document(), "amqpproducer", "test_producer.py"
    )
    test_src = open(test_file, encoding="utf-8").read()
    type_assertion_lines = [
        line
        for line in test_src.splitlines()
        if "assert" in line and "type" in line and "==" in line
    ]
    assert type_assertion_lines, "expected at least one CloudEvents type assertion"
    assert all(
        "JP.TEPCO.Denkiyoho.amqp.Info" not in line for line in type_assertion_lines
    ), "generated test must not assert the transport-infixed map key as the CloudEvents type"
    assert any(
        "JP.TEPCO.Denkiyoho.Info" in line for line in type_assertion_lines
    ), "generated test must assert the resolved envelopemetadata.type.value"


def test_mqttclient_body_is_bytes_not_str():
    """The MQTT PUBLISH payload MUST be bytes. ``to_byte_array`` returns
    ``str`` for text content types; the client must coerce to bytes
    before handing to cloudevents-sdk / paho-mqtt so receivers do not
    have to double-decode JSON.
    """
    src = _generate_mqtt_client_src()
    assert "byte_data = data.to_byte_array(content_type.replace(" in src, (
        "client.py must call to_byte_array on the dataclass"
    )
    # The coercion guard must be immediately downstream.
    assert "isinstance(byte_data, str)" in src and "byte_data.encode('utf-8')" in src, (
        "client.py must coerce byte_data str -> bytes before constructing "
        "the CloudEvent (otherwise the wire body is a JSON string literal "
        "containing JSON)"
    )
    # Final payload coercion guard for both content modes.
    assert "isinstance(payload, dict)" in src, (
        "client.py must coerce structured-mode dict payload to bytes "
        "(otherwise paho-mqtt crashes on dict payloads)"
    )
    assert "isinstance(payload, str)" in src, (
        "client.py must coerce str payload to bytes before publish so the "
        "wire representation matches the declared content-type byte-for-byte"
    )


def test_mqttclient_time_uritemplate_is_normalized_before_cloudevent_creation():
    """MQTT client must expose `_time` while still accepting legacy time placeholders."""
    src = _generate_mqtt_client_src_from_document(_build_mqtt_time_document())
    assert "def _resolve_cloudevents_time(" in src
    assert "_time: typing.Optional[typing.Union[str, datetime]] = None" in src
    assert "event_time: Optional[str] = None" in src
    assert '"{event_time}".format(event_time=event_time)' in src
    assert 'attributes["time"] = _resolve_cloudevents_time(_time, attributes.get("time"))' in src


def _build_identity_template_document(protocol):
    document = _build_mqtt_time_document()
    messagegroup = document["messagegroups"]["Example.Mqtt"]
    messagegroup["protocol"] = protocol
    message = messagegroup["messages"]["Example.Event"]
    message["protocol"] = protocol
    message["envelopemetadata"]["subject"] = {
        "type": "uritemplate", "value": "items/{identity}",
    }
    message["dataschema"]["properties"] = {"identity": {"type": "string"}}
    message["protocoloptions"] = {
        "topic_name": "example/items/{identity}/latest",
        "properties": {
            "subject": {"type": "uritemplate", "value": "items/{identity}"},
        },
        "message_annotations": {
            "x-opt-partition-key": {"type": "uritemplate", "value": "items/{identity}"},
        },
    }
    document["endpoints"] = {
        "Example.Kafka": {
            "protocol": "Kafka",
            "messagegroups": ["#/messagegroups/Example.Mqtt"],
            "protocoloptions": {"options": {"key": "items/{identity}"}},
        },
    }
    return document


@pytest.mark.parametrize("identity,encoded", [
    ("TEST_SITE_A2/A10", "TEST_SITE_A2%2FA10"),
    ("site+#%", "site%2B%23%25"),
    ("site with space", "site%20with%20space"),
    ("site-\u00fc", "site-%C3%BC"),
    ("site{road}", "site%7Broad%7D"),
    ("site%2FA", "site%252FA"),
    ("site-_.~123", "site-_.~123"),
])
def test_mqttclient_percent_encoded_identity_roundtrip(identity, encoded):
    from types import SimpleNamespace
    from unittest.mock import Mock

    async def exercise():
        module, client_class = _load_generated_mqtt_client_module_from_document(
            _build_identity_template_document("MQTT/5.0"),
            template_args=["uri_template_encoding=percent"],
        )
        fake_client = Mock()
        generated_client = client_class(
            fake_client, content_mode="binary", loop=asyncio.get_running_loop(),
        )
        payload = json.dumps({"identity": identity}).encode("utf-8")
        data = SimpleNamespace(to_byte_array=lambda content_type: payload)
        await generated_client.publish_example_event(
            identity=identity, data=data, _time="2026-01-02T03:04:05Z",
        )
        published = fake_client.publish.call_args
        topic = published.args[0] if published.args else published.kwargs["topic"]
        body = published.args[1] if len(published.args) > 1 else published.kwargs["payload"]
        assert topic == f"example/items/{encoded}/latest"
        assert json.loads(body) == {"identity": identity}
        properties = dict(published.kwargs["properties"].UserProperty)
        assert properties["subject"] == f"items/{encoded}"
        pattern = module._build_topic_regex("example/items/{identity}/latest")
        assert pattern.fullmatch(topic)
        assert module._extract_topic_parameters(topic, pattern) == {"identity": identity}
        assert module._topic_to_mqtt_wildcard("example/items/{identity}/latest") == "example/items/+/latest"
        assert module._apply_topic_template(
            "example/{identity}/{road}", {"identity": "site{road}", "road": "A2/A10"},
        ) == "example/site%7Broad%7D/A2%2FA10"

    asyncio.run(exercise())


def test_mqttclient_legacy_template_routing_remains_default():
    module, _ = _load_generated_mqtt_client_module_from_document(
        _build_identity_template_document("MQTT/5.0"),
    )
    topic = module._apply_topic_template("example/{identity}/latest", {"identity": "site%2FA"})
    assert topic == "example/site%2FA/latest"
    assert module._extract_topic_parameters(
        topic, module._build_topic_regex("example/{identity}/latest"),
    ) == {"identity": "site%2FA"}
    assert module._apply_topic_template(
        "example/{identity}/latest", {"identity": "A2/A10"},
    ) == "example/A2/A10/latest"


@pytest.mark.parametrize("style,protocol", [
    ("kafkaproducer", "Kafka"),
    ("amqpproducer", "AMQP/1.0"),
])
@pytest.mark.parametrize("encoding", ["legacy", "percent"])
@pytest.mark.parametrize("identity,legacy_expected,percent_expected", [
    ("TEST_SITE_A2/A10%2F", "items/TEST_SITE_A2/A10%2F", "items/TEST_SITE_A2%2FA10%252F"),
    ("SITE/" + "A" * 140, "items/SITE/" + "A" * 140, "items/SITE%2F" + "A" * 140),
])
def test_producer_identity_subject_and_key_encoding(style, protocol, encoding, identity, legacy_expected, percent_expected):
    import ast
    from types import SimpleNamespace
    from urllib.parse import quote

    _, entrypoint = _generate_python_entrypoint_from_document(
        _build_identity_template_document(protocol), style, "producer.py",
        template_args=[f"uri_template_encoding={encoding}"],
    )
    parsed = ast.parse(open(entrypoint, encoding="utf-8").read(), filename=entrypoint)
    producer = next(
        node for node in parsed.body if isinstance(node, ast.ClassDef)
        and any(isinstance(method, ast.FunctionDef) and method.name.startswith("send_") for method in node.body)
    )
    method = next(node for node in producer.body if isinstance(node, ast.FunctionDef) and node.name.startswith("send_"))
    assignments = [
        node for node in ast.walk(method)
        if isinstance(node, ast.Assign) and (
            any(isinstance(target, ast.Name) and target.id in {"attributes", "kafka_key", "annotation_value"} for target in node.targets)
            or any(isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name)
                   and target.value.id == "amqp_msg" and target.attr == "subject" for target in node.targets)
        )
    ]
    assert assignments
    namespace = {
        "_identity": identity,
        "_event_time": "2026-01-02T03:04:05Z",
        "content_type": "application/json",
        "quote": quote,
        "amqp_msg": SimpleNamespace(),
    }
    exec(compile(ast.Module(body=assignments, type_ignores=[]), entrypoint, "exec"), namespace)
    expected = percent_expected if encoding == "percent" else legacy_expected
    assert namespace["attributes"]["subject"] == expected
    if style == "kafkaproducer":
        assert namespace["kafka_key"] == expected
    else:
        assert namespace["amqp_msg"].subject == expected
        assert namespace["annotation_value"] == (expected if encoding == "percent" else expected[:128])


def test_uri_template_encoding_rejects_unknown_mode(capsys, caplog):
    with pytest.raises(AssertionError):
        _generate_python_project_from_document(
            _build_identity_template_document("MQTT/5.0"), "mqttclient", "test_invalid_encoding",
            template_args=["uri_template_encoding=unknown"],
        )
    captured = capsys.readouterr()
    assert "uri_template_encoding must be 'legacy' or 'percent'" in captured.out + captured.err + caplog.text


@pytest.mark.parametrize("callback_style", ["v1", "v2"])
def test_mqttclient_connect_waits_for_successful_authentication(callback_style):
    """Generated MQTT connect() must not return until on_connect reports success."""
    async def exercise():
        _, client_class = _load_generated_mqtt_client_module_from_document(_build_mqtt_time_document())
        loop = asyncio.get_running_loop()
        fake_client = _DelayedMqttConnectFakeClient(loop, outcome="success", callback_style=callback_style)
        generated_client = client_class(fake_client, loop=loop)
        await generated_client.connect("mqtt.example", keepalive=1)
        assert fake_client.connect_calls == [("mqtt.example", 1883, 1)]
        assert fake_client.loop_start_calls == 1
        assert fake_client.loop_stop_calls == 0
        assert fake_client.authenticated is True

    asyncio.run(exercise())

@pytest.mark.parametrize("callback_style", ["v1", "v2"])
def test_mqttclient_connect_raises_on_failed_authentication(callback_style):
    """Generated MQTT connect() must surface auth failures instead of returning early."""
    async def exercise():
        _, client_class = _load_generated_mqtt_client_module_from_document(_build_mqtt_time_document())
        loop = asyncio.get_running_loop()
        fake_client = _DelayedMqttConnectFakeClient(loop, outcome="connect-failure", callback_style=callback_style)
        generated_client = client_class(fake_client, loop=loop)
        with pytest.raises(ConnectionError, match="MQTT connect failed"):
            await generated_client.connect("mqtt.example", keepalive=1)
        assert fake_client.loop_start_calls == 1
        assert fake_client.loop_stop_calls == 1
        assert fake_client.authenticated is False

    asyncio.run(exercise())

@pytest.mark.parametrize("callback_style", ["v1", "v2"])
def test_mqttclient_connect_raises_when_disconnected_before_connack(callback_style):
    """Generated MQTT connect() must fail deterministically if the broker drops the connection mid-handshake."""
    async def exercise():
        _, client_class = _load_generated_mqtt_client_module_from_document(_build_mqtt_time_document())
        loop = asyncio.get_running_loop()
        fake_client = _DelayedMqttConnectFakeClient(loop, outcome="disconnect-failure", callback_style=callback_style)
        generated_client = client_class(fake_client, loop=loop)
        with pytest.raises(ConnectionError, match="MQTT connect failed"):
            await generated_client.connect("mqtt.example", keepalive=1)
        assert fake_client.loop_start_calls == 1
        assert fake_client.loop_stop_calls == 1

    asyncio.run(exercise())

def test_mqttclient_connect_propagates_sync_connect_errors():
    """Synchronous client.connect() failures must propagate immediately without starting the network loop."""
    async def exercise():
        _, client_class = _load_generated_mqtt_client_module_from_document(_build_mqtt_time_document())
        loop = asyncio.get_running_loop()
        fake_client = _DelayedMqttConnectFakeClient(loop, outcome="sync-error")
        generated_client = client_class(fake_client, loop=loop)
        with pytest.raises(OSError, match="socket setup failed"):
            await generated_client.connect("mqtt.example", keepalive=1)
        assert fake_client.loop_start_calls == 0
        assert fake_client.loop_stop_calls == 0

    asyncio.run(exercise())


def test_mqttclient_connect_uses_mqtt_v5_enhanced_auth_for_token():
    """Regression for #432: a bearer token passed to connect() must be presented
    via MQTT v5 Enhanced Authentication (OAUTH2-JWT) CONNECT properties, not as a
    username/password (which silently fails CONNACK against Azure Event Grid and
    leaves publish() queueing locally)."""
    async def exercise():
        _, client_class = _load_generated_mqtt_client_module_from_document(_build_mqtt_time_document())
        loop = asyncio.get_running_loop()
        fake_client = _DelayedMqttConnectFakeClient(loop, outcome="success")
        generated_client = client_class(fake_client, loop=loop)
        await generated_client.connect("mqtt.example", token="header.payload.signature", keepalive=1)
        props = fake_client.connect_properties
        assert props is not None, "connect() must send MQTT v5 CONNECT properties when a token is supplied"
        assert getattr(props, "AuthenticationMethod", None) == "OAUTH2-JWT"
        assert getattr(props, "AuthenticationData", None) == b"header.payload.signature"

    asyncio.run(exercise())


def test_mqttclient_connect_without_token_sends_no_properties():
    """The default (token-less) connect path must remain unchanged so it keeps
    working with MQTT v3.1.1 clients that reject CONNECT properties."""
    async def exercise():
        _, client_class = _load_generated_mqtt_client_module_from_document(_build_mqtt_time_document())
        loop = asyncio.get_running_loop()
        fake_client = _DelayedMqttConnectFakeClient(loop, outcome="success")
        generated_client = client_class(fake_client, loop=loop)
        await generated_client.connect("mqtt.example", keepalive=1)
        assert fake_client.connect_properties is None

    asyncio.run(exercise())


@pytest.mark.parametrize("source_builder,document_builder", [
    (_generate_kafka_producer_src_from_document, _build_kafka_time_document),
    (_generate_amqp_producer_src_from_document, _build_amqp_time_document),
    (_generate_mqtt_client_src_from_document, _build_mqtt_time_document),
    (_generate_eh_producer_src_from_document, _build_eh_time_document),
    (_generate_sb_producer_src_from_document, _build_sb_time_document),
])
def test_generated_py_time_placeholder_without_uritemplate_type_falls_back_to_now(source_builder, document_builder):
    """Placeholder-looking catalog time values without ``type: uritemplate`` must not survive into runtime validation."""
    src = source_builder(_build_untyped_time_placeholder_document(document_builder))
    assert '"time": "{event_time}"' not in src
    assert re.search(r'"time":\s*None\b', src), src
    assert 'attributes["time"] = _resolve_cloudevents_time(_time, attributes.get("time"))' in src


@pytest.mark.parametrize("style,entrypoint_name,document_builder", [
    ("kafkaproducer", "producer.py", _build_kafka_time_document),
    ("amqpproducer", "producer.py", _build_amqp_time_document),
    ("mqttclient", "client.py", _build_mqtt_time_document),
])
def test_generated_py_cloudevents_time_helpers_validate_and_resolve(style, entrypoint_name, document_builder):
    """Generated Python CloudEvents helpers must validate and resolve time values."""
    module = _load_generated_python_module_from_document(
        document_builder(),
        style,
        entrypoint_name,
    )
    assert module._normalize_cloudevents_time(None) is None
    assert module._normalize_cloudevents_time(datetime(2024, 1, 2, 3, 4, 5)) == "2024-01-02T03:04:05Z"
    assert module._normalize_cloudevents_time("2024-01-02T03:04:05.123456") == "2024-01-02T03:04:05.123456Z"
    assert module._normalize_cloudevents_time("2024-01-02t03:04:05z") == "2024-01-02T03:04:05Z"
    assert module._resolve_cloudevents_time(None, "2024-01-02T03:04:05.123456") == "2024-01-02T03:04:05.123456Z"
    assert module._resolve_cloudevents_time("2024-01-02t03:04:05z", "2024-01-01T00:00:00Z") == "2024-01-02T03:04:05Z"
    assert module._resolve_cloudevents_time(None, None).endswith("Z")
    with pytest.raises(ValueError, match="RFC 3339"):
        module._normalize_cloudevents_time("2024-01-02")


def _generate_eh_producer_src(xreg_relpath="test/xreg/lightbulb.xreg.json"):
    """Generate the Python Event Hubs producer for the given fixture."""
    import glob
    tmpdirname = tempfile.mkdtemp()
    _generate_with_template_args(
        os.path.join(project_root, xreg_relpath.replace('/', os.sep)),
        tmpdirname,
        "test_eh_introspect",
        "ehproducer",
        [],
    )
    producer_files = glob.glob(os.path.join(tmpdirname, "**", "producer.py"), recursive=True)
    assert producer_files, "no producer.py emitted under " + tmpdirname
    return open(producer_files[0], encoding="utf-8").read()


def _generate_sb_producer_src(xreg_relpath="test/xreg/lightbulb.xreg.json"):
    """Generate the Python Service Bus producer for the given fixture."""
    import glob
    tmpdirname = tempfile.mkdtemp()
    _generate_with_template_args(
        os.path.join(project_root, xreg_relpath.replace('/', os.sep)),
        tmpdirname,
        "test_sb_introspect",
        "sbproducer",
        [],
    )
    producer_files = glob.glob(os.path.join(tmpdirname, "**", "producer.py"), recursive=True)
    assert producer_files, "no producer.py emitted under " + tmpdirname
    return open(producer_files[0], encoding="utf-8").read()


def test_ehproducer_emits_cloudevents_prefix_not_cloudevents_underscore():
    """Event Hubs producer must use the CE-AMQP §3.1 ``cloudEvents:``
    prefix on application-properties; the previous ``cloudEvents_``
    (underscore) form is not recognized by spec-compliant CE consumers
    such as azure-servicebus ``CloudEvent.from_message``.
    """
    src = _generate_eh_producer_src("test/xreg/lightbulb.xreg.json")
    assert 'event_data.properties["cloudEvents:"+key[3:]]' in src, (
        "ehproducer must map cloudevents-sdk 'ce-' headers to "
        "'cloudEvents:' application-properties (CE-AMQP §3.1)"
    )
    assert "cloudEvents_" not in src, (
        "ehproducer must not emit the non-spec 'cloudEvents_' "
        "(underscore) prefix on application-properties"
    )


def test_ehproducer_body_is_bytes_not_str():
    """Event Hubs producer must coerce JSON ``str`` payloads to bytes
    before constructing ``EventData`` so the wire body is a binary AMQP
    data section, not a string section containing escaped JSON.
    """
    src = _generate_eh_producer_src("test/xreg/lightbulb.xreg.json")
    assert "byte_data = data.to_byte_array(content_type.replace(" in src
    assert "isinstance(byte_data, str)" in src and "byte_data.encode('utf-8')" in src, (
        "ehproducer must coerce to_byte_array str result to bytes before "
        "handing to the CloudEvent constructor"
    )
    assert "isinstance(body, str)" in src and "body.encode('utf-8')" in src, (
        "ehproducer must coerce cloudevents-sdk body str to bytes before "
        "constructing EventData (avoids AMQP string section + JSON double-encode)"
    )


def test_ehproducer_exposes_time_override_argument():
    """Event Hubs producer must expose `_time` while preserving legacy placeholders."""
    src = _generate_eh_producer_src_from_document(_build_eh_time_document())
    assert "def _resolve_cloudevents_time(" in src
    assert "_time: typing.Optional[typing.Union[str, datetime]] = None" in src
    assert "_time_tag: typing.Optional[str] = None" in src
    assert '"{time_tag}".format(time_tag=_time_tag)' in src
    assert 'attributes["time"] = _resolve_cloudevents_time(_time, attributes.get("time"))' in src


def test_sbproducer_emits_cloudevents_prefix():
    """Service Bus producer already maps to 'cloudEvents:' — guard the
    mapping against regressions.
    """
    src = _generate_sb_producer_src("test/xreg/lightbulb.xreg.json")
    assert 'message.application_properties["cloudEvents:"+key[3:]]' in src, (
        "sbproducer must keep mapping 'ce-' headers to 'cloudEvents:' "
        "application-properties (CE-AMQP §3.1)"
    )


def test_sbproducer_body_is_bytes_not_str():
    """Service Bus producer must coerce JSON ``str`` payloads to bytes
    before constructing ``ServiceBusMessage`` so the wire body is a
    binary AMQP data section.
    """
    src = _generate_sb_producer_src("test/xreg/lightbulb.xreg.json")
    assert "isinstance(byte_data, str)" in src and "byte_data.encode('utf-8')" in src, (
        "sbproducer must coerce to_byte_array str result to bytes before "
        "handing to the CloudEvent constructor"
    )
    assert "isinstance(body, str)" in src and "body.encode('utf-8')" in src, (
        "sbproducer must coerce cloudevents-sdk body str to bytes before "
        "constructing ServiceBusMessage"
    )


def test_sbproducer_exposes_time_override_argument():
    """Service Bus producer must expose `_time` while preserving legacy placeholders."""
    src = _generate_sb_producer_src_from_document(_build_sb_time_document())
    assert "def _resolve_cloudevents_time(" in src
    assert "_time: typing.Optional[typing.Union[str, datetime]] = None" in src
    assert "_time_tag: typing.Optional[str] = None" in src
    assert '"{time_tag}".format(time_tag=_time_tag)' in src
    assert 'attributes["time"] = _resolve_cloudevents_time(_time, attributes.get("time"))' in src


def test_kafkaproducer_emits_resilient_flush_method():
    """Generated Kafka producer must have a flush() method with retry/backoff."""
    import glob
    tmpdirname = tempfile.mkdtemp()
    sys.argv = ['xrcg', 'generate',
                '--definitions', os.path.join(project_root, "test/xreg/contoso-erp.xreg.json"),
                '--output', tmpdirname,
                '--projectname', 'FlushTest',
                '--style', 'kafkaproducer',
                '--language', 'py']
    assert xrcg.cli() == 0
    files = glob.glob(os.path.join(tmpdirname, "**", "producer.py"), recursive=True)
    assert files, "no producer.py emitted"
    src = open(files[0], encoding="utf-8").read()
    assert "def flush(self" in src
    assert "timeout: float = 30" in src
    assert "retries: int = 3" in src
    assert "backoff_factor: float = 2.0" in src
    assert "RuntimeError" in src
    assert "time.sleep(backoff_factor ** attempt)" in src
    # The send method should call self.flush() not self.producer.flush()
    assert "self.flush()" in src
    assert "self.producer.flush()" not in src
