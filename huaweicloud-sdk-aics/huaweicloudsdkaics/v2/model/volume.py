# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class Volume:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'size': 'int',
        'is_root': 'bool',
        'is_bind': 'bool',
        'volume_type': 'str',
        'volume_id': 'str'
    }

    attribute_map = {
        'size': 'size',
        'is_root': 'is_root',
        'is_bind': 'is_bind',
        'volume_type': 'volume_type',
        'volume_id': 'volume_id'
    }

    def __init__(self, size=None, is_root=None, is_bind=None, volume_type=None, volume_id=None):
        r"""Volume

        The model defined in huaweicloud sdk

        :param size: **参数解释** : EVS盘大小，单位GB。 **取值范围** : 1~32768。 
        :type size: int
        :param is_root: **参数解释** : 是否系统盘。 **取值范围** :  - true - false 
        :type is_root: bool
        :param is_bind: **参数解释** : 磁盘是否为创建时强绑定的磁盘，强绑定的磁盘不允许卸载。 **取值范围** :  - true：强绑定的磁盘，不允许卸载 - false：非强绑定的磁盘，允许卸载 
        :type is_bind: bool
        :param volume_type: **参数解释** : EVS盘类型。 **取值范围** : 不涉及。 
        :type volume_type: str
        :param volume_id: **参数解释** : EVS盘的ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type volume_id: str
        """
        
        

        self._size = None
        self._is_root = None
        self._is_bind = None
        self._volume_type = None
        self._volume_id = None
        self.discriminator = None

        if size is not None:
            self.size = size
        if is_root is not None:
            self.is_root = is_root
        if is_bind is not None:
            self.is_bind = is_bind
        if volume_type is not None:
            self.volume_type = volume_type
        if volume_id is not None:
            self.volume_id = volume_id

    @property
    def size(self):
        r"""Gets the size of this Volume.

        **参数解释** : EVS盘大小，单位GB。 **取值范围** : 1~32768。 

        :return: The size of this Volume.
        :rtype: int
        """
        return self._size

    @size.setter
    def size(self, size):
        r"""Sets the size of this Volume.

        **参数解释** : EVS盘大小，单位GB。 **取值范围** : 1~32768。 

        :param size: The size of this Volume.
        :type size: int
        """
        self._size = size

    @property
    def is_root(self):
        r"""Gets the is_root of this Volume.

        **参数解释** : 是否系统盘。 **取值范围** :  - true - false 

        :return: The is_root of this Volume.
        :rtype: bool
        """
        return self._is_root

    @is_root.setter
    def is_root(self, is_root):
        r"""Sets the is_root of this Volume.

        **参数解释** : 是否系统盘。 **取值范围** :  - true - false 

        :param is_root: The is_root of this Volume.
        :type is_root: bool
        """
        self._is_root = is_root

    @property
    def is_bind(self):
        r"""Gets the is_bind of this Volume.

        **参数解释** : 磁盘是否为创建时强绑定的磁盘，强绑定的磁盘不允许卸载。 **取值范围** :  - true：强绑定的磁盘，不允许卸载 - false：非强绑定的磁盘，允许卸载 

        :return: The is_bind of this Volume.
        :rtype: bool
        """
        return self._is_bind

    @is_bind.setter
    def is_bind(self, is_bind):
        r"""Sets the is_bind of this Volume.

        **参数解释** : 磁盘是否为创建时强绑定的磁盘，强绑定的磁盘不允许卸载。 **取值范围** :  - true：强绑定的磁盘，不允许卸载 - false：非强绑定的磁盘，允许卸载 

        :param is_bind: The is_bind of this Volume.
        :type is_bind: bool
        """
        self._is_bind = is_bind

    @property
    def volume_type(self):
        r"""Gets the volume_type of this Volume.

        **参数解释** : EVS盘类型。 **取值范围** : 不涉及。 

        :return: The volume_type of this Volume.
        :rtype: str
        """
        return self._volume_type

    @volume_type.setter
    def volume_type(self, volume_type):
        r"""Sets the volume_type of this Volume.

        **参数解释** : EVS盘类型。 **取值范围** : 不涉及。 

        :param volume_type: The volume_type of this Volume.
        :type volume_type: str
        """
        self._volume_type = volume_type

    @property
    def volume_id(self):
        r"""Gets the volume_id of this Volume.

        **参数解释** : EVS盘的ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The volume_id of this Volume.
        :rtype: str
        """
        return self._volume_id

    @volume_id.setter
    def volume_id(self, volume_id):
        r"""Sets the volume_id of this Volume.

        **参数解释** : EVS盘的ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param volume_id: The volume_id of this Volume.
        :type volume_id: str
        """
        self._volume_id = volume_id

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, Volume):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
