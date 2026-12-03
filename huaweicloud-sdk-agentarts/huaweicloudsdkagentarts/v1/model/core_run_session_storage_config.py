# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreRunSessionStorageConfig:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'mount_path': 'str'
    }

    attribute_map = {
        'mount_path': 'mount_path'
    }

    def __init__(self, mount_path=None):
        r"""CoreRunSessionStorageConfig

        The model defined in huaweicloud sdk

        :param mount_path: **参数解释**: 会话存储挂载到运行时的目录路径。 **约束限制**: 一旦配置后不可关闭。必须为/home, /mnt, /data, /tmp，或上述目录的子目录。不能包含相对路径段（&#39;.&#39;或&#39;..&#39;），不同挂载目录之间，禁止相同或存在包含关系。 **取值范围**: 长度2-4000字符。 **默认取值**: 不涉及。
        :type mount_path: str
        """
        
        

        self._mount_path = None
        self.discriminator = None

        if mount_path is not None:
            self.mount_path = mount_path

    @property
    def mount_path(self):
        r"""Gets the mount_path of this CoreRunSessionStorageConfig.

        **参数解释**: 会话存储挂载到运行时的目录路径。 **约束限制**: 一旦配置后不可关闭。必须为/home, /mnt, /data, /tmp，或上述目录的子目录。不能包含相对路径段（'.'或'..'），不同挂载目录之间，禁止相同或存在包含关系。 **取值范围**: 长度2-4000字符。 **默认取值**: 不涉及。

        :return: The mount_path of this CoreRunSessionStorageConfig.
        :rtype: str
        """
        return self._mount_path

    @mount_path.setter
    def mount_path(self, mount_path):
        r"""Sets the mount_path of this CoreRunSessionStorageConfig.

        **参数解释**: 会话存储挂载到运行时的目录路径。 **约束限制**: 一旦配置后不可关闭。必须为/home, /mnt, /data, /tmp，或上述目录的子目录。不能包含相对路径段（'.'或'..'），不同挂载目录之间，禁止相同或存在包含关系。 **取值范围**: 长度2-4000字符。 **默认取值**: 不涉及。

        :param mount_path: The mount_path of this CoreRunSessionStorageConfig.
        :type mount_path: str
        """
        self._mount_path = mount_path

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
        if not isinstance(other, CoreRunSessionStorageConfig):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
