"""Shared pytest fixtures for the Manim tutorials project."""

import pytest
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, patch
import numpy as np


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    temp_dir = tempfile.mkdtemp()
    yield Path(temp_dir)
    shutil.rmtree(temp_dir)


@pytest.fixture
def sample_image_path(temp_dir):
    """Create a sample image file for testing."""
    image_path = temp_dir / "test_image.jpg"
    # Create a minimal file to simulate an image
    image_path.write_bytes(b"\xff\xd8\xff\xe0\x00\x10JFIF")
    return image_path


@pytest.fixture
def mock_manim_config():
    """Mock Manim configuration for testing."""
    config = Mock()
    config.frame_width = 14.2222222
    config.frame_height = 8.0
    config.frame_rate = 60
    config.pixel_width = 1920
    config.pixel_height = 1080
    config.background_color = "#000000"
    return config


@pytest.fixture
def mock_scene():
    """Mock Manim scene for testing."""
    scene = Mock()
    scene.camera = Mock()
    scene.mobjects = []
    scene.add = Mock()
    scene.remove = Mock()
    scene.play = Mock()
    scene.wait = Mock()
    return scene


@pytest.fixture
def sample_coordinates():
    """Provide sample coordinate arrays for testing."""
    return {
        'circle': np.array([[np.cos(t), np.sin(t), 0] for t in np.linspace(0, 2*np.pi, 100)]),
        'line': np.array([[t, 0, 0] for t in np.linspace(-2, 2, 50)]),
        'square': np.array([[-1, -1, 0], [1, -1, 0], [1, 1, 0], [-1, 1, 0], [-1, -1, 0]])
    }


@pytest.fixture
def mock_numpy_arrays():
    """Mock numpy arrays commonly used in animations."""
    return {
        'zeros': np.zeros((10, 3)),
        'ones': np.ones((5, 3)),
        'random': np.random.rand(20, 3)
    }


@pytest.fixture
def template_scene_content():
    """Provide template scene content for testing."""
    return '''from __future__ import annotations

from manimlib import *
import numpy as np

class TestScene(FrameScene):
    def construct(self):
        pass
'''


@pytest.fixture
def mock_file_system(temp_dir):
    """Mock file system structure for testing."""
    # Create some mock project files
    test_files = {
        'template.py': '''from manimlib import *
class Template(FrameScene):
    def construct(self):
        pass''',
        'images': {
            'test.jpg': b'fake_image_data',
            'test.png': b'fake_png_data'
        }
    }
    
    for filename, content in test_files.items():
        if filename == 'images':
            images_dir = temp_dir / 'images'
            images_dir.mkdir()
            for img_name, img_content in content.items():
                (images_dir / img_name).write_bytes(img_content)
        else:
            (temp_dir / filename).write_text(content)
    
    return temp_dir


@pytest.fixture(autouse=True)
def suppress_manim_warnings():
    """Suppress Manim warnings during testing."""
    with patch('warnings.warn'):
        yield


@pytest.fixture
def mock_animation_methods():
    """Mock common animation methods."""
    return {
        'FadeIn': Mock(),
        'FadeOut': Mock(),
        'Transform': Mock(),
        'Write': Mock(),
        'ShowCreation': Mock(),
        'DrawBorderThenFill': Mock()
    }


@pytest.fixture
def color_constants():
    """Provide color constants for testing."""
    return {
        'WHITE': '#FFFFFF',
        'BLACK': '#000000',
        'RED': '#FF0000',
        'GREEN': '#00FF00',
        'BLUE': '#0000FF',
        'YELLOW': '#FFFF00'
    }


@pytest.fixture(scope="session")
def project_root():
    """Get the project root directory."""
    return Path(__file__).parent.parent


@pytest.fixture
def clean_environment():
    """Ensure clean test environment."""
    # Store original state
    original_cwd = Path.cwd()
    
    yield
    
    # Restore original state
    import os
    os.chdir(original_cwd)