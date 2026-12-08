CREATE TABLE accounts (
    id UUID NOT NULL, 
    email VARCHAR(320) NOT NULL, 
    password_hash VARCHAR(255) NOT NULL, 
    role VARCHAR(16) DEFAULT 'learner' NOT NULL, 
    verified_at TIMESTAMP WITH TIME ZONE, 
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    PRIMARY KEY (id), 
    CONSTRAINT ck_accounts_email_lower CHECK (email = lower(email)), 
    CONSTRAINT ck_accounts_role CHECK (role IN ('learner', 'tutor')), 
    CONSTRAINT uq_accounts_email UNIQUE (email)
);

CREATE TABLE verification_tokens (
    id UUID NOT NULL, 
    account_id UUID NOT NULL, 
    token_hash VARCHAR(64) NOT NULL, 
    expires_at TIMESTAMP WITH TIME ZONE NOT NULL, 
    consumed_at TIMESTAMP WITH TIME ZONE, 
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    PRIMARY KEY (id), 
    FOREIGN KEY(account_id) REFERENCES accounts (id) ON DELETE CASCADE, 
    UNIQUE (token_hash)
);

CREATE INDEX ix_verification_tokens_account ON verification_tokens (account_id);

CREATE TABLE login_sessions (
    id UUID NOT NULL, 
    account_id UUID NOT NULL, 
    token_hash VARCHAR(64) NOT NULL, 
    expires_at TIMESTAMP WITH TIME ZONE NOT NULL, 
    revoked_at TIMESTAMP WITH TIME ZONE, 
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    PRIMARY KEY (id), 
    FOREIGN KEY(account_id) REFERENCES accounts (id) ON DELETE CASCADE, 
    UNIQUE (token_hash)
);

CREATE INDEX ix_login_sessions_account ON login_sessions (account_id);
