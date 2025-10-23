from bson import ObjectId
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Union
from datetime import datetime
from enum import Enum

# ======================================================
# ENUMS
# ======================================================

class UserType(str, Enum):
    ADMIN = "admin"
    MANAGER = "manager"
    LIVREUR = "livreur"
    CLIENT = "client"

class ClientType(str, Enum):
    STANDARD = "standard"
    VIP = "vip"
    FIDEL = "fidel"

class CommandeStatus(str, Enum):
    EN_ATTENTE = "en_attente"
    ACCEPTEE = "acceptee"
    EN_LIVRAISON = "en_livraison"
    LIVREE = "livree"
    ANNULEE = "annulee"

class VehicleType(str, Enum):
    CAMION = "camion"
    VOITURE = "voiture"
    MOTO = "moto"

# ======================================================
# UTILITAIRE POUR LES ObjectId
# ======================================================

def generate_object_id():
    return ObjectId()

# ======================================================
# ADMINISTRATEUR
# ======================================================

class Administrateur(BaseModel):
    id: ObjectId = Field(default_factory=generate_object_id, alias="_id")
    nom: str
    email: EmailStr
    password: str
    telephone: str
    date_creation: datetime = Field(default_factory=datetime.now)
    date_modification: datetime = Field(default_factory=datetime.now)

    class Config:
        json_encoders = {ObjectId: str}

# ======================================================
# CLIENT
# ======================================================

class Client(BaseModel):
    id: ObjectId = Field(default_factory=generate_object_id, alias="_id")
    nom: str
    email: EmailStr
    password: str
    telephone: str
    address: str
    type_client: ClientType = ClientType.STANDARD
    actif: bool = True
    date_inscription: datetime = Field(default_factory=datetime.now)
    date_modification: datetime = Field(default_factory=datetime.now)

    class Config:
        json_encoders = {ObjectId: str}

# ======================================================
# LIVREUR
# ======================================================

class Livreur(BaseModel):
    id: ObjectId = Field(default_factory=generate_object_id, alias="_id")
    nom: str
    email: EmailStr
    password: str
    telephone: str
    vehicle_type: VehicleType = VehicleType.MOTO
    immatriculation: str
    disponible: bool = True
    actif: bool = True
    date_creation: datetime = Field(default_factory=datetime.now)
    date_modification: datetime = Field(default_factory=datetime.now)

    class Config:
        json_encoders = {ObjectId: str}

# ======================================================
# MANAGER
# ======================================================

class Manager(BaseModel):
    id: ObjectId = Field(default_factory=generate_object_id, alias="_id")
    nom: str
    email: EmailStr
    password: str
    telephone: str
    actif: bool = True
    date_creation: datetime = Field(default_factory=datetime.now)
    date_modification: datetime = Field(default_factory=datetime.now)

    class Config:
        json_encoders = {ObjectId: str}

# ======================================================
# RESTAURANT (Manager 1:N Restaurant)
# ======================================================

class Restaurant(BaseModel):
    id: ObjectId = Field(default_factory=generate_object_id, alias="_id")
    nom: str
    email: EmailStr
    addresse: str
    manager_id: ObjectId = Field(..., description="FK -> managers._id")
    telephone: str
    date_creation: datetime = Field(default_factory=datetime.now)
    date_modification: datetime = Field(default_factory=datetime.now)

    class Config:
        json_encoders = {ObjectId: str}

# ======================================================
# COMMANDE (Client 1:N Commande / Commande 1:1 Annonce)
# ======================================================

class Commande(BaseModel):
    id: ObjectId = Field(default_factory=generate_object_id, alias="_id")
    client_id: ObjectId = Field(..., description="FK -> clients._id")
    restaurant_id: ObjectId = Field(..., description="FK -> restaurants._id")
    description: str
    statut: CommandeStatus = CommandeStatus.EN_ATTENTE
    prix_article: float
    fraix_livraison: float
    prix_total: float
    address_livraison: str
    annonce_id: Optional[ObjectId] = Field(None, description="FK -> annonces._id")
    date_creation: datetime = Field(default_factory=datetime.now)
    date_modification: datetime = Field(default_factory=datetime.now)

    class Config:
        json_encoders = {ObjectId: str}

# ======================================================
# ANNONCE (Restaurant 1:N Annonce / Livreur N:1)
# ======================================================

class Annonce(BaseModel):
    id: ObjectId = Field(default_factory=generate_object_id, alias="_id")
    titre: str
    description: str
    commande_id: ObjectId = Field(..., description="FK -> commandes._id")
    restaurant_id: ObjectId = Field(..., description="FK -> restaurants._id")
    livreur_id: Optional[ObjectId] = Field(None, description="FK -> livreurs._id")
    prix: float
    statut: CommandeStatus = CommandeStatus.EN_ATTENTE
    date_creation: datetime = Field(default_factory=datetime.now)
    date_modification: datetime = Field(default_factory=datetime.now)

    class Config:
        json_encoders = {ObjectId: str}

# ======================================================
# NOTIFICATION (morphique)
# ======================================================

class Notification(BaseModel):
    id: ObjectId = Field(default_factory=generate_object_id, alias="_id")
    user_type: UserType
    user_id: ObjectId
    titre: str
    message: str
    is_read: bool = False
    date_creation: datetime = Field(default_factory=datetime.now)

    class Config:
        json_encoders = {ObjectId: str}

# ======================================================
# LOG (morphique)
# ======================================================

class Log(BaseModel):
    id: ObjectId = Field(default_factory=generate_object_id, alias="_id")
    user_type: UserType
    user_id: ObjectId
    action: str
    detail: str
    date_creation: datetime = Field(default_factory=datetime.now)

    class Config:
        json_encoders = {ObjectId: str}
