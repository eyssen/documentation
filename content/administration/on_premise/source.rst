==============
Source install
==============

eYssen runs directly from its source code. There is no separate installer: download the source code,
prepare the environment, and start the server.

The server is started and stopped from the command line, where the settings can be overridden with
`command-line parameters
<https://www.odoo.com/documentation/18.0/developer/reference/cli.html#reference-cmdline>`_ without
needing to edit a configuration file. It is also easy to keep (and run) multiple versions of eYssen
side-by-side.

Fetch the sources
-----------------

The source code of eYssen is available in the `eYssen repository on GitHub
<https://github.com/eyssen/eyssen>`_. There are two ways to obtain it: as a ZIP **archive** or
through **Git**.

Archive
~~~~~~~

On the page of the `repository <https://github.com/eyssen/eyssen>`_, select the branch of the
version (e.g., `18.0`), click :guilabel:`Code`, and select :guilabel:`Download ZIP`. Then, extract
the archive.

.. _install/source/git:

Git
~~~

.. note::
   It is required to have `Git <https://git-scm.com/>`_ installed, and it is recommended to have a
   basic knowledge of Git commands to proceed.

To clone the repository, choose between cloning with HTTPS or SSH. In most cases, the best option is
HTTPS. Replace `18.0` with the version to install.

.. tabs::

   .. group-tab:: Linux

      .. tabs::

         .. tab:: Clone with HTTPS

            .. code-block:: console

               $ git clone --branch 18.0 https://github.com/eyssen/eyssen.git

         .. tab:: Clone with SSH

            .. code-block:: console

               $ git clone --branch 18.0 git@github.com:eyssen/eyssen.git

   .. group-tab:: Windows

      .. tabs::

         .. tab:: Clone with HTTPS

            .. code-block:: doscon

               C:\> git clone --branch 18.0 https://github.com/eyssen/eyssen.git

         .. tab:: Clone with SSH

            .. code-block:: doscon

               C:\> git clone --branch 18.0 git@github.com:eyssen/eyssen.git

   .. group-tab:: Mac OS

      .. tabs::

         .. tab:: Clone with HTTPS

            .. code-block:: console

               $ git clone --branch 18.0 https://github.com/eyssen/eyssen.git

         .. tab:: Clone with SSH

            .. code-block:: console

               $ git clone --branch 18.0 git@github.com:eyssen/eyssen.git

.. _install/source/prepare:

Prepare
-------

Python
~~~~~~

eYssen requires **Python 3.12** or later to run.

.. tabs::

   .. group-tab:: Linux

      Use a package manager to download and install Python 3 if needed.

   .. group-tab:: Windows

      `Download the latest version of Python 3 <https://www.python.org/downloads/windows/>`_ and
      install it.

      During installation, check **Add Python 3 to PATH**, then click **Customize Installation** and
      make sure that **pip** is checked.

   .. group-tab:: Mac OS

      Use a package manager (`Homebrew <https://brew.sh/>`_, `MacPorts <https://www.macports.org>`_)
      to download and install Python 3 if needed.

.. note::
   If Python 3 is already installed, make sure that the version is 3.12 or above, as previous
   versions are not compatible with eYssen.

   .. tabs::

      .. group-tab:: Linux

         .. code-block:: console

            $ python3 --version

      .. group-tab:: Windows

         .. code-block:: doscon

            C:\> python --version

      .. group-tab:: Mac OS

         .. code-block:: console

            $ python3 --version

   Verify that `pip <https://pip.pypa.io>`_ is also installed for this version.

   .. tabs::

      .. group-tab:: Linux

         .. code-block:: console

            $ pip3 --version

      .. group-tab:: Windows

         .. code-block:: doscon

            C:\> pip --version

      .. group-tab:: Mac OS

         .. code-block:: console

            $ pip3 --version

PostgreSQL
~~~~~~~~~~

eYssen uses PostgreSQL as its database management system.

.. tabs::

   .. group-tab:: Linux

      Use a package manager to download and install PostgreSQL (supported versions: 12.0 or above).
      It can be achieved by executing the following:

      .. code-block:: console

         $ sudo apt install postgresql postgresql-client

   .. group-tab:: Windows

      `Download PostgreSQL <https://www.postgresql.org/download/windows>`_ (supported versions: 12.0
      or above) and install it.

   .. group-tab:: Mac OS

      Use `Postgres.app <https://postgresapp.com>`_ to download and install PostgreSQL (supported
      version: 12.0 or above).

      .. tip::
         To make the command line tools bundled with Postgres.app available, make sure to set up the
         `$PATH` variable by following the `Postgres.app CLI tools instructions
         <https://postgresapp.com/documentation/cli-tools.html>`_.

By default, the only user is `postgres`. As eYssen forbids connecting as `postgres`, create a new
PostgreSQL user.

.. tabs::

   .. group-tab:: Linux

      .. code-block:: console

         $ sudo -u postgres createuser -d -R -S $USER
         $ createdb $USER

      .. note::
         Because the PostgreSQL user has the same name as the Unix login, it is possible to connect
         to the database without a password.

   .. group-tab:: Windows

      #. Add PostgreSQL's `bin` directory (by default:
         :file:`C:\\Program Files\\PostgreSQL\\<version>\\bin`) to the `PATH`.
      #. Create a postgres user with a password using the pg admin gui:

         #. Open **pgAdmin**.
         #. Double-click the server to create a connection.
         #. Select :menuselection:`Object --> Create --> Login/Group Role`.
         #. Enter the username in the **Role Name** field (e.g., `odoo`).
         #. Open the **Definition** tab, enter a password (e.g., `odoo`), and click **Save**.
         #. Open the **Privileges** tab and switch **Can login?** to `Yes` and **Create database?**
            to `Yes`.

   .. group-tab:: Mac OS

      .. code-block:: console

         $ sudo -u postgres createuser -d -R -S $USER
         $ createdb $USER

      .. note::
         Because the PostgreSQL user has the same name as the Unix login, it is possible to connect
         to the database without a password.

.. _install/dependencies:

Dependencies
~~~~~~~~~~~~

.. tabs::

   .. group-tab:: Linux

      Using **distribution packages** is the preferred way of installing dependencies.
      Alternatively, install the Python dependencies with **pip**.

      .. tabs::

         .. tab:: Debian/Ubuntu

            On Debian/Ubuntu, the following commands should install the required packages:

            .. code-block:: console

               $ cd eyssen
               $ sudo ./setup/debinstall.sh

            The `setup/debinstall.sh` script will parse the `debian/control
            <{GITHUB_PATH}/debian/control>`_ file and install the found packages. Then, install the
            additional Python packages of eYssen, listed in the :file:`requirements-eyssen.txt`
            file, with **pip**.

         .. tab:: Install with pip

            .. warning::
               Using pip may lead to security issues and broken dependencies; only do this if you
               know what you are doing.

            As some of the Python packages need a compilation step, they require system libraries to
            be installed.

            On Debian/Ubuntu, the following command should install these required libraries:

            .. code-block:: console

               $ sudo apt install python3-pip libldap2-dev libpq-dev libsasl2-dev

            The dependencies are listed in the :file:`requirements.txt` and
            :file:`requirements-eyssen.txt` files located at the root of the eYssen directory.

            .. tip::
               It can be preferable not to mix Python module packages between different instances of
               eYssen or with the system. However, it is possible to use `virtualenv
               <https://pypi.org/project/virtualenv/>`_ to create isolated Python environments.

            Navigate to the path of the eYssen installation (:file:`eYssenPath`) and run **pip** on
            the requirements files to install the requirements for the current user.

            .. code-block:: console

               $ cd /eYssenPath
               $ pip install -r requirements.txt -r requirements-eyssen.txt

   .. group-tab:: Windows

      Before installing the dependencies, download and install the `Build Tools for Visual
      Studio <https://visualstudio.microsoft.com/downloads/>`_. Select **C++ build tools** in the
      **Workloads** tab and install them when prompted.

      The dependencies are listed in the :file:`requirements.txt` and :file:`requirements-eyssen.txt`
      files located at the root of the eYssen directory.

         .. tip::
            It can be preferable not to mix Python module packages between different instances of
            eYssen or with the system. However, it is possible to use `virtualenv
            <https://pypi.org/project/virtualenv/>`_ to create isolated Python environments.

      Navigate to the path of the eYssen installation (`eYssenPath`) and run **pip** on the
      requirements files in a terminal **with Administrator privileges**:

      .. code-block:: doscon

         C:\> cd \eYssenPath
         C:\> pip install setuptools wheel
         C:\> pip install -r requirements.txt -r requirements-eyssen.txt

   .. group-tab:: Mac OS

      The dependencies are listed in the :file:`requirements.txt` and :file:`requirements-eyssen.txt`
      files located at the root of the eYssen directory.

         .. tip::
            It can be preferable not to mix Python module packages between different instances of
            eYssen or with the system. However, it is possible to use `virtualenv
            <https://pypi.org/project/virtualenv/>`_ to create isolated Python environments.

      Navigate to the path of the eYssen installation (`eYssenPath`) and run **pip** on the
      requirements files:

      .. code-block:: console

         $ cd /eYssenPath
         $ pip3 install setuptools wheel
         $ pip3 install -r requirements.txt -r requirements-eyssen.txt

      .. warning::
         Non-Python dependencies must be installed with a package manager (`Homebrew
         <https://brew.sh/>`_, `MacPorts <https://www.macports.org>`_).

         #. Download and install the **Command Line Tools**:

            .. code-block:: console

               $ xcode-select --install

         #. Use the package manager to install non-Python dependencies.

.. note::
   For languages using a **right-to-left interface** (such as Arabic or Hebrew), the `rtlcss`
   package is required.

   .. tabs::

      .. group-tab:: Linux

         #. Download and install **nodejs** and **npm** with a package manager.
         #. Install `rtlcss`:

            .. code-block:: console

               $ sudo npm install -g rtlcss

      .. group-tab:: Windows

         #. Download and install `nodejs <https://nodejs.org/en/download>`_.
         #. Install `rtlcss`:

            .. code-block:: doscon

               C:\> npm install -g rtlcss

         #. Edit the system environment's variable `PATH` to add the folder where `rtlcss.cmd` is
            located (typically: :file:`C:\\Users\\<user>\\AppData\\Roaming\\npm\\`).

      .. group-tab:: Mac OS

         #. Download and install **nodejs** with a package manager (`Homebrew <https://brew.sh/>`_,
            `MacPorts <https://www.macports.org>`_).
         #. Install `rtlcss`:

            .. code-block:: console

               $ sudo npm install -g rtlcss

.. warning::
   `wkhtmltopdf` is not installed through **pip** and must be installed manually in `version 0.12.6
   <https://github.com/wkhtmltopdf/packaging/releases/tag/0.12.6.1-3>`_ for it to support headers
   and footers. Check out the `wkhtmltopdf wiki <https://github.com/odoo/odoo/wiki/Wkhtmltopdf>`_
   for more details on the various versions.

.. _install/source/running_odoo:

Running eYssen
--------------

Once all dependencies are set up, eYssen can be launched by running `odoo-bin`, the command-line
interface of the server. It is located at the root of the eYssen directory.

To configure the server, either specify `command-line arguments
<https://www.odoo.com/documentation/18.0/developer/reference/cli.html#reference-cmdline-server>`_ or
a `configuration file
<https://www.odoo.com/documentation/18.0/developer/reference/cli.html#reference-cmdline-config>`_.

Common necessary configurations are:

- PostgreSQL user and password.
- Custom addon paths beyond the defaults to load custom modules.

A typical way to run the server would be:

.. tabs::

   .. group-tab:: Linux

      .. code-block:: console

         $ cd /eYssenPath
         $ python3 odoo-bin --addons-path=addons -d mydb

      Where `eYssenPath` is the path of the eYssen installation, and `mydb` is the name
      of the PostgreSQL database.

   .. group-tab:: Windows

      .. code-block:: doscon

         C:\> cd eYssenPath/
         C:\> python odoo-bin -r dbuser -w dbpassword --addons-path=addons -d mydb

      Where `eYssenPath` is the path of the eYssen installation, `dbuser` is the
      PostgreSQL login, `dbpassword` is the PostgreSQL password, and `mydb` is the name of the
      PostgreSQL database.

   .. group-tab:: Mac OS

      .. code-block:: console

         $ cd /eYssenPath
         $ python3 odoo-bin --addons-path=addons -d mydb

      Where `eYssenPath` is the path of the eYssen installation, and `mydb` is the name
      of the PostgreSQL database.

After the server has started (the INFO log `odoo.modules.loading: Modules loaded.` is printed), open
http://localhost:8069 in a web browser and log into the eYssen database with the base administrator
account: use `admin` as the email and, again, `admin` as the password.

.. tip::
   - From there, create and manage new :doc:`users <../../applications/general/users>`.
   - The user account used to log into eYssen's web interface differs from the ``--db_user`` CLI
     argument.

.. seealso::
   `The list of CLI arguments for odoo-bin
   <https://www.odoo.com/documentation/18.0/developer/reference/cli.html>`_
