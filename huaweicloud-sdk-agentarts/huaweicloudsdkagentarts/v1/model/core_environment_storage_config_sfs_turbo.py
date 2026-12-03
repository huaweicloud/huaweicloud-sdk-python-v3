# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreEnvironmentStorageConfigSfsTurbo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'sfs_turbo_id': 'str',
        'sfs_path': 'str',
        'user_id': 'int',
        'group_id': 'int',
        'mount_path': 'str',
        'read_only': 'bool'
    }

    attribute_map = {
        'sfs_turbo_id': 'sfs_turbo_id',
        'sfs_path': 'sfs_path',
        'user_id': 'user_id',
        'group_id': 'group_id',
        'mount_path': 'mount_path',
        'read_only': 'read_only'
    }

    def __init__(self, sfs_turbo_id=None, sfs_path=None, user_id=None, group_id=None, mount_path=None, read_only=None):
        r"""CoreEnvironmentStorageConfigSfsTurbo

        The model defined in huaweicloud sdk

        :param sfs_turbo_id: **参数解释**： SFSTurbo实例ID。可以通过SFSTurbo控制台或SFS查询接口获取。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。
        :type sfs_turbo_id: str
        :param sfs_path: **参数解释**： SFSTurbo存储的目录路径。 **约束限制**： 若有值则必须以&#39;/&#39;开头，不能包含&#39;..&#39;。 **取值范围**： 长度为0-4096个字符。 **默认取值**： /
        :type sfs_path: str
        :param user_id: **参数解释**： 挂载目录的用户ID（UID）。 **约束限制**： 不涉及。 **取值范围**： 0-4294967295。 **默认取值**： 1000
        :type user_id: int
        :param group_id: **参数解释**： 挂载目录的用户组ID（GID）。 **约束限制**： 不涉及。 **取值范围**： 0-4294967295。 **默认取值**： 1000
        :type group_id: int
        :param mount_path: **参数解释**： 挂载到运行时的目录路径。 **约束限制**： 不同挂载目录之间，禁止相同或存在包含关系。 **取值范围**： 必须为/home,/mnt,/data,/tmp，或上述目录的子目录，不能包含&#39;..&#39;。 **默认取值**： 不涉及。
        :type mount_path: str
        :param read_only: **参数解释**： 是否以只读方式挂载。 **约束限制**： 不涉及。 **取值范围**： - true：以只读方式挂载。 - false：以读写方式挂载。 **默认取值**： false
        :type read_only: bool
        """
        
        

        self._sfs_turbo_id = None
        self._sfs_path = None
        self._user_id = None
        self._group_id = None
        self._mount_path = None
        self._read_only = None
        self.discriminator = None

        self.sfs_turbo_id = sfs_turbo_id
        if sfs_path is not None:
            self.sfs_path = sfs_path
        if user_id is not None:
            self.user_id = user_id
        if group_id is not None:
            self.group_id = group_id
        self.mount_path = mount_path
        if read_only is not None:
            self.read_only = read_only

    @property
    def sfs_turbo_id(self):
        r"""Gets the sfs_turbo_id of this CoreEnvironmentStorageConfigSfsTurbo.

        **参数解释**： SFSTurbo实例ID。可以通过SFSTurbo控制台或SFS查询接口获取。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :return: The sfs_turbo_id of this CoreEnvironmentStorageConfigSfsTurbo.
        :rtype: str
        """
        return self._sfs_turbo_id

    @sfs_turbo_id.setter
    def sfs_turbo_id(self, sfs_turbo_id):
        r"""Sets the sfs_turbo_id of this CoreEnvironmentStorageConfigSfsTurbo.

        **参数解释**： SFSTurbo实例ID。可以通过SFSTurbo控制台或SFS查询接口获取。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :param sfs_turbo_id: The sfs_turbo_id of this CoreEnvironmentStorageConfigSfsTurbo.
        :type sfs_turbo_id: str
        """
        self._sfs_turbo_id = sfs_turbo_id

    @property
    def sfs_path(self):
        r"""Gets the sfs_path of this CoreEnvironmentStorageConfigSfsTurbo.

        **参数解释**： SFSTurbo存储的目录路径。 **约束限制**： 若有值则必须以'/'开头，不能包含'..'。 **取值范围**： 长度为0-4096个字符。 **默认取值**： /

        :return: The sfs_path of this CoreEnvironmentStorageConfigSfsTurbo.
        :rtype: str
        """
        return self._sfs_path

    @sfs_path.setter
    def sfs_path(self, sfs_path):
        r"""Sets the sfs_path of this CoreEnvironmentStorageConfigSfsTurbo.

        **参数解释**： SFSTurbo存储的目录路径。 **约束限制**： 若有值则必须以'/'开头，不能包含'..'。 **取值范围**： 长度为0-4096个字符。 **默认取值**： /

        :param sfs_path: The sfs_path of this CoreEnvironmentStorageConfigSfsTurbo.
        :type sfs_path: str
        """
        self._sfs_path = sfs_path

    @property
    def user_id(self):
        r"""Gets the user_id of this CoreEnvironmentStorageConfigSfsTurbo.

        **参数解释**： 挂载目录的用户ID（UID）。 **约束限制**： 不涉及。 **取值范围**： 0-4294967295。 **默认取值**： 1000

        :return: The user_id of this CoreEnvironmentStorageConfigSfsTurbo.
        :rtype: int
        """
        return self._user_id

    @user_id.setter
    def user_id(self, user_id):
        r"""Sets the user_id of this CoreEnvironmentStorageConfigSfsTurbo.

        **参数解释**： 挂载目录的用户ID（UID）。 **约束限制**： 不涉及。 **取值范围**： 0-4294967295。 **默认取值**： 1000

        :param user_id: The user_id of this CoreEnvironmentStorageConfigSfsTurbo.
        :type user_id: int
        """
        self._user_id = user_id

    @property
    def group_id(self):
        r"""Gets the group_id of this CoreEnvironmentStorageConfigSfsTurbo.

        **参数解释**： 挂载目录的用户组ID（GID）。 **约束限制**： 不涉及。 **取值范围**： 0-4294967295。 **默认取值**： 1000

        :return: The group_id of this CoreEnvironmentStorageConfigSfsTurbo.
        :rtype: int
        """
        return self._group_id

    @group_id.setter
    def group_id(self, group_id):
        r"""Sets the group_id of this CoreEnvironmentStorageConfigSfsTurbo.

        **参数解释**： 挂载目录的用户组ID（GID）。 **约束限制**： 不涉及。 **取值范围**： 0-4294967295。 **默认取值**： 1000

        :param group_id: The group_id of this CoreEnvironmentStorageConfigSfsTurbo.
        :type group_id: int
        """
        self._group_id = group_id

    @property
    def mount_path(self):
        r"""Gets the mount_path of this CoreEnvironmentStorageConfigSfsTurbo.

        **参数解释**： 挂载到运行时的目录路径。 **约束限制**： 不同挂载目录之间，禁止相同或存在包含关系。 **取值范围**： 必须为/home,/mnt,/data,/tmp，或上述目录的子目录，不能包含'..'。 **默认取值**： 不涉及。

        :return: The mount_path of this CoreEnvironmentStorageConfigSfsTurbo.
        :rtype: str
        """
        return self._mount_path

    @mount_path.setter
    def mount_path(self, mount_path):
        r"""Sets the mount_path of this CoreEnvironmentStorageConfigSfsTurbo.

        **参数解释**： 挂载到运行时的目录路径。 **约束限制**： 不同挂载目录之间，禁止相同或存在包含关系。 **取值范围**： 必须为/home,/mnt,/data,/tmp，或上述目录的子目录，不能包含'..'。 **默认取值**： 不涉及。

        :param mount_path: The mount_path of this CoreEnvironmentStorageConfigSfsTurbo.
        :type mount_path: str
        """
        self._mount_path = mount_path

    @property
    def read_only(self):
        r"""Gets the read_only of this CoreEnvironmentStorageConfigSfsTurbo.

        **参数解释**： 是否以只读方式挂载。 **约束限制**： 不涉及。 **取值范围**： - true：以只读方式挂载。 - false：以读写方式挂载。 **默认取值**： false

        :return: The read_only of this CoreEnvironmentStorageConfigSfsTurbo.
        :rtype: bool
        """
        return self._read_only

    @read_only.setter
    def read_only(self, read_only):
        r"""Sets the read_only of this CoreEnvironmentStorageConfigSfsTurbo.

        **参数解释**： 是否以只读方式挂载。 **约束限制**： 不涉及。 **取值范围**： - true：以只读方式挂载。 - false：以读写方式挂载。 **默认取值**： false

        :param read_only: The read_only of this CoreEnvironmentStorageConfigSfsTurbo.
        :type read_only: bool
        """
        self._read_only = read_only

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
        if not isinstance(other, CoreEnvironmentStorageConfigSfsTurbo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
