# Database Migration Setup Guide

## 🗄️ New UserProfile Model

After adding the new `UserProfile` model to store additional user information, you need to create and run database migrations.

## 📋 Steps to Set Up

### 1. Create Migration
Run this command in your terminal from the `Auth_project` directory:

```bash
python manage.py makemigrations
```

This will create a new migration file for the `UserProfile` model.

### 2. Apply Migration
Run this command to apply the migration to your database:

```bash
python manage.py migrate
```

### 3. Verify Migration
Check that the migration was applied successfully:

```bash
python manage.py showmigrations
```

## 🔧 What the Migration Does

The new migration will:
- Create a `UserProfile` table in your database
- Link it to the existing `User` table with a one-to-one relationship
- Add fields for:
  - `phone_number` (optional)
  - `city` (optional)
  - `created_at` (automatic timestamp)
  - `updated_at` (automatic timestamp)

## 🚀 After Migration

Once the migration is complete:
1. New users will automatically get a `UserProfile` created when they register
2. The admin interface will show the new `UserProfile` model
3. Users can see their profile information in the dashboard
4. All existing functionality will continue to work

## ⚠️ Important Notes

- **Backup your database** before running migrations in production
- The migration is backward compatible
- Existing users won't have profiles until they log in again (optional)
- All new registrations will automatically create profiles

## 🐛 Troubleshooting

If you encounter any issues:

1. **Check migration status:**
   ```bash
   python manage.py showmigrations app
   ```

2. **Reset migrations (if needed):**
   ```bash
   python manage.py migrate app zero
   python manage.py migrate app
   ```

3. **Check for conflicts:**
   ```bash
   python manage.py makemigrations --dry-run
   ```

## 📱 Testing the New Features

After migration, test:
1. User registration with additional information
2. Redirect to login page after registration
3. Success message on login page
4. User profile display in dashboard
5. Admin interface for UserProfile

## 🔗 Related Files

- `app/models.py` - UserProfile model definition
- `app/views.py` - Updated register view
- `app/admin.py` - Admin interface for UserProfile
- `app/templates/register.html` - Enhanced registration form
- `app/templates/login.html` - Success message display
- `app/templates/auth/dashboard.html` - Profile information display
