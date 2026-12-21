Todo_List/
├── app.py                  # ONLY entry point - routes to controllers, no logic
├── config/
│   └── db_config.py        # MongoDB Atlas connection, st.secrets only
├── models/
│   ├── user_model.py       # User + Session
│   ├── list_model.py       # List CRUD + owner check
│   └── item_model.py       # Item CRUD + owner check
├── controllers/
│   ├── auth_controller.py  # signup / login / logout / session validate
│   ├── list_controller.py  # create / rename / delete list
│   └── item_controller.py  # add / edit / toggle / delete item
├── views/
│   ├── auth_view.py        # Login / Signup UI
│   ├── dashboard_view.py   # Lists sidebar + items main
│   └── components.py       # Buttons, error messages, empty states
├── services/
│   ├── security.py         # bcrypt, SHA256, Fernet, rate-limit, validation
│   └── audit.py            # audit_logs insert
├── .streamlit/
│   └── secrets.toml        # LOCAL ONLY - NEVER COMMIT
├── .gitignore              # Must include .streamlit/secrets.toml, __pycache__, .env
├── requirements.txt        # streamlit, pymongo, bcrypt, cryptography
└── README.md