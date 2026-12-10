"""Generate the offline project skeleton named by a card's build marker."""

import json
from pathlib import PurePosixPath


def starter_files(card):
    slug = card["id"]
    title = card["title"]
    stack = card["stack"]
    marker = stack["marker"]
    if PurePosixPath(marker).name != marker:
        raise ValueError("expected a root build marker")
    files = {
        "AGENTS.md": (
            "# Project workspace\n\n"
            "Work inside this directory. Use the installed toolchain and local inputs. "
            "Run the available checks before giving a handoff. Use staged sample files and "
            "headless output when a real display or device is unavailable.\n"
        ),
        "LIBRARIES.md": f"# {stack['language']}\n\nBuild with `{stack['build']}`. "
                        f"Check with `{stack['test']}`.\n\n"
                        "The starter uses the standard library or runtime. Add only dependencies "
                        "available in the offline toolchain or staged for the session.\n",
        ".gitignore": "build/\ntarget/\nnode_modules/\n__pycache__/\n*.pyc\nbin/\nobj/\n",
        "README.md": f"# {title}\n\nOffline starter for {slug}.\n",
    }
    quoted = json.dumps(slug)
    if marker == "pyproject.toml":
        files[marker] = f"[project]\nname = {quoted}\nversion = \"0.1.0\"\nrequires-python = \">=3.10\"\n"
        files["src/main.py"] = f"PROJECT = {quoted}\n\nif __name__ == \"__main__\":\n    print(PROJECT)\n"
        files["tests/test_smoke.py"] = (
            "import unittest\nfrom src.main import PROJECT\n\n"
            f"class StarterTest(unittest.TestCase):\n    def test_project_name(self):\n"
            f"        self.assertEqual(PROJECT, {quoted})\n"
        )
    elif marker == "Cargo.toml":
        files[marker] = f"[package]\nname = {quoted}\nversion = \"0.1.0\"\nedition = \"2021\"\n"
        files["src/main.rs"] = (
            f"const PROJECT: &str = {quoted};\n\nfn main() {{ println!(\"{{PROJECT}}\"); }}\n"
            f"\n#[cfg(test)]\nmod tests {{\n    #[test]\n    fn project_name() {{\n"
            f"        assert_eq!(super::PROJECT, {quoted});\n    }}\n}}\n"
        )
    elif marker == "go.mod":
        files[marker] = f"module example.invalid/{slug}\n\ngo 1.20\n"
        files["main.go"] = f"package main\n\nimport \"fmt\"\n\nconst project = {quoted}\n\nfunc main() {{ fmt.Println(project) }}\n"
        files["main_test.go"] = (
            f"package main\n\nimport \"testing\"\n\n"
            f"func TestProjectName(t *testing.T) {{\n"
            f"    if project != {quoted} {{\n        t.Fatal(project)\n    }}\n}}\n"
        )
    elif marker == "CMakeLists.txt":
        cpp = stack["language"].startswith("C++")
        language, suffix = ("CXX", "cpp") if cpp else ("C", "c")
        files[marker] = (
            f"cmake_minimum_required(VERSION 3.16)\nproject(shortlist LANGUAGES {language})\n"
            f"add_executable(project_main src/main.{suffix})\nenable_testing()\n"
            f"add_test(NAME project_name COMMAND project_main)\n"
            f"set_tests_properties(project_name PROPERTIES PASS_REGULAR_EXPRESSION {quoted})\n"
        )
        files[f"src/main.{suffix}"] = f"#include <stdio.h>\n\nint main(void) {{\n    puts({quoted});\n    return 0;\n}}\n"
    elif marker == "package.json":
        files[marker] = json.dumps(
            {"name": slug, "private": True, "type": "module", "scripts": {"test": "node --test"}},
            indent=2,
        ) + "\n"
        files["src/main.ts"] = f"export const project: string = {quoted};\n"
        files["src/cli.ts"] = "import { project } from './main.ts';\nconsole.log(project);\n"
        files["tests/starter.test.ts"] = (
            "import { test } from 'node:test';\nimport { strictEqual } from 'node:assert';\n"
            "import { project } from '../src/main.ts';\n"
            f"test('project name', () => strictEqual(project, {quoted}));\n"
        )
    elif marker.endswith(".csproj"):
        def cs_project(source):
            return (
                '<Project Sdk="Microsoft.NET.Sdk">\n  <PropertyGroup>\n'
                '    <OutputType>Exe</OutputType>\n    <TargetFramework>net8.0</TargetFramework>\n'
                '    <EnableDefaultCompileItems>false</EnableDefaultCompileItems>\n'
                '  </PropertyGroup>\n  <ItemGroup>\n'
                f'    <Compile Include="{source}" />\n'
                '  </ItemGroup>\n</Project>\n'
            )
        files[marker] = cs_project("src/Program.cs")
        files["tests/Smoke.csproj"] = cs_project("Smoke.cs").replace(
            "  </ItemGroup>", f'    <ProjectReference Include="../{marker}" />\n  </ItemGroup>'
        )
        files["src/Program.cs"] = (
            "using System;\n\nConsole.WriteLine(ProjectInfo.Name);\n\n"
            f"public static class ProjectInfo {{ public const string Name = {quoted}; }}\n"
        )
        files["tests/Smoke.cs"] = f"return ProjectInfo.Name == {quoted} ? 0 : 1;\n"
        files["NuGet.Config"] = '<?xml version="1.0"?>\n<configuration><packageSources><clear /></packageSources></configuration>\n'
        files["LIBRARIES.md"] += (
            "\nBefore running the .NET build or test, restore the SDK and local project references with "
            f"`dotnet restore {marker} --configfile NuGet.Config` and "
            "`dotnet restore tests/Smoke.csproj --configfile NuGet.Config`.\n"
        )
    else:
        raise ValueError(f"unsupported build marker: {marker}")
    assert marker in files
    return files
