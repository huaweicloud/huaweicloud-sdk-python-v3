# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreEnvironmentStorageConfigSessionStorage:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'mount_path': 'str',
        'uid': 'int',
        'gid': 'int',
        'umask': 'str',
        'default_permissions': 'bool'
    }

    attribute_map = {
        'mount_path': 'mount_path',
        'uid': 'uid',
        'gid': 'gid',
        'umask': 'umask',
        'default_permissions': 'default_permissions'
    }

    def __init__(self, mount_path=None, uid=None, gid=None, umask=None, default_permissions=None):
        r"""CoreEnvironmentStorageConfigSessionStorage

        The model defined in huaweicloud sdk

        :param mount_path: **参数解释**： 会话存储挂载到运行时的目录路径。 **约束限制**： 一旦配置后不可关闭。必须为/home,/mnt,/data,/tmp，或上述目录的子目录。不能包含相对路径段（&#39;.&#39;或&#39;..&#39;），不同挂载目录之间，禁止相同或存在包含关系。 **取值范围**： 长度2-4000字符。 **默认取值**： 不涉及。
        :type mount_path: str
        :param uid: **参数解释**： 会话存储目录的用户ID（UID）。 **约束限制**： 不涉及。 **取值范围**： 0-65535。 **默认取值**： 不涉及。
        :type uid: int
        :param gid: **参数解释**： 会话存储目录的用户组ID（GID）。 **约束限制**： 不涉及。 **取值范围**： 0-65535。 **默认取值**： 不涉及。
        :type gid: int
        :param umask: **参数解释**： 会话存储目录的umask权限掩码。 **约束限制**： 3-4位八进制数。 **取值范围**： 符合正则^[0-7]{3,4}$。 **默认取值**： 不涉及。
        :type umask: str
        :param default_permissions: **参数解释**： 是否使用默认权限。 **约束限制**： 不涉及。 **取值范围**： - true：使用默认权限。 - false：不使用默认权限。 **默认取值**： 不涉及。
        :type default_permissions: bool
        """
        
        

        self._mount_path = None
        self._uid = None
        self._gid = None
        self._umask = None
        self._default_permissions = None
        self.discriminator = None

        if mount_path is not None:
            self.mount_path = mount_path
        if uid is not None:
            self.uid = uid
        if gid is not None:
            self.gid = gid
        if umask is not None:
            self.umask = umask
        if default_permissions is not None:
            self.default_permissions = default_permissions

    @property
    def mount_path(self):
        r"""Gets the mount_path of this CoreEnvironmentStorageConfigSessionStorage.

        **参数解释**： 会话存储挂载到运行时的目录路径。 **约束限制**： 一旦配置后不可关闭。必须为/home,/mnt,/data,/tmp，或上述目录的子目录。不能包含相对路径段（'.'或'..'），不同挂载目录之间，禁止相同或存在包含关系。 **取值范围**： 长度2-4000字符。 **默认取值**： 不涉及。

        :return: The mount_path of this CoreEnvironmentStorageConfigSessionStorage.
        :rtype: str
        """
        return self._mount_path

    @mount_path.setter
    def mount_path(self, mount_path):
        r"""Sets the mount_path of this CoreEnvironmentStorageConfigSessionStorage.

        **参数解释**： 会话存储挂载到运行时的目录路径。 **约束限制**： 一旦配置后不可关闭。必须为/home,/mnt,/data,/tmp，或上述目录的子目录。不能包含相对路径段（'.'或'..'），不同挂载目录之间，禁止相同或存在包含关系。 **取值范围**： 长度2-4000字符。 **默认取值**： 不涉及。

        :param mount_path: The mount_path of this CoreEnvironmentStorageConfigSessionStorage.
        :type mount_path: str
        """
        self._mount_path = mount_path

    @property
    def uid(self):
        r"""Gets the uid of this CoreEnvironmentStorageConfigSessionStorage.

        **参数解释**： 会话存储目录的用户ID（UID）。 **约束限制**： 不涉及。 **取值范围**： 0-65535。 **默认取值**： 不涉及。

        :return: The uid of this CoreEnvironmentStorageConfigSessionStorage.
        :rtype: int
        """
        return self._uid

    @uid.setter
    def uid(self, uid):
        r"""Sets the uid of this CoreEnvironmentStorageConfigSessionStorage.

        **参数解释**： 会话存储目录的用户ID（UID）。 **约束限制**： 不涉及。 **取值范围**： 0-65535。 **默认取值**： 不涉及。

        :param uid: The uid of this CoreEnvironmentStorageConfigSessionStorage.
        :type uid: int
        """
        self._uid = uid

    @property
    def gid(self):
        r"""Gets the gid of this CoreEnvironmentStorageConfigSessionStorage.

        **参数解释**： 会话存储目录的用户组ID（GID）。 **约束限制**： 不涉及。 **取值范围**： 0-65535。 **默认取值**： 不涉及。

        :return: The gid of this CoreEnvironmentStorageConfigSessionStorage.
        :rtype: int
        """
        return self._gid

    @gid.setter
    def gid(self, gid):
        r"""Sets the gid of this CoreEnvironmentStorageConfigSessionStorage.

        **参数解释**： 会话存储目录的用户组ID（GID）。 **约束限制**： 不涉及。 **取值范围**： 0-65535。 **默认取值**： 不涉及。

        :param gid: The gid of this CoreEnvironmentStorageConfigSessionStorage.
        :type gid: int
        """
        self._gid = gid

    @property
    def umask(self):
        r"""Gets the umask of this CoreEnvironmentStorageConfigSessionStorage.

        **参数解释**： 会话存储目录的umask权限掩码。 **约束限制**： 3-4位八进制数。 **取值范围**： 符合正则^[0-7]{3,4}$。 **默认取值**： 不涉及。

        :return: The umask of this CoreEnvironmentStorageConfigSessionStorage.
        :rtype: str
        """
        return self._umask

    @umask.setter
    def umask(self, umask):
        r"""Sets the umask of this CoreEnvironmentStorageConfigSessionStorage.

        **参数解释**： 会话存储目录的umask权限掩码。 **约束限制**： 3-4位八进制数。 **取值范围**： 符合正则^[0-7]{3,4}$。 **默认取值**： 不涉及。

        :param umask: The umask of this CoreEnvironmentStorageConfigSessionStorage.
        :type umask: str
        """
        self._umask = umask

    @property
    def default_permissions(self):
        r"""Gets the default_permissions of this CoreEnvironmentStorageConfigSessionStorage.

        **参数解释**： 是否使用默认权限。 **约束限制**： 不涉及。 **取值范围**： - true：使用默认权限。 - false：不使用默认权限。 **默认取值**： 不涉及。

        :return: The default_permissions of this CoreEnvironmentStorageConfigSessionStorage.
        :rtype: bool
        """
        return self._default_permissions

    @default_permissions.setter
    def default_permissions(self, default_permissions):
        r"""Sets the default_permissions of this CoreEnvironmentStorageConfigSessionStorage.

        **参数解释**： 是否使用默认权限。 **约束限制**： 不涉及。 **取值范围**： - true：使用默认权限。 - false：不使用默认权限。 **默认取值**： 不涉及。

        :param default_permissions: The default_permissions of this CoreEnvironmentStorageConfigSessionStorage.
        :type default_permissions: bool
        """
        self._default_permissions = default_permissions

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
        if not isinstance(other, CoreEnvironmentStorageConfigSessionStorage):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
