====================
RoboSapiensIO Client
====================

Requirements
============

- ``uv`` `installed <https://docs.astral.sh/uv/getting-started/installation/>`__

Usage
=====

By installing
-------------

.. code-block:: bash

   uv pip install .
   rsc

Without installing
------------------

.. code-block:: bash

   uv run python -m rsio_client

Development
===========

You should grab all the requirements first.

.. code-block:: bash

   uv pip install -r pyproject.toml --extra dev --extra test --extra doc

Don't forget to run the tests after making changes.

.. code-block:: bash

   uv pip install -e . # Optional
   uv run pytest tests

You can also build the documentation.

.. code-block:: bash

   uv run sphinx-build -b html ./docs public
