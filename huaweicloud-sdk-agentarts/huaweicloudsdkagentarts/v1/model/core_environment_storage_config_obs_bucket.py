# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreEnvironmentStorageConfigObsBucket:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'bucket_name': 'str',
        'bucket_path': 'str',
        'mount_path': 'str',
        'read_only': 'bool'
    }

    attribute_map = {
        'bucket_name': 'bucket_name',
        'bucket_path': 'bucket_path',
        'mount_path': 'mount_path',
        'read_only': 'read_only'
    }

    def __init__(self, bucket_name=None, bucket_path=None, mount_path=None, read_only=None):
        r"""CoreEnvironmentStorageConfigObsBucket

        The model defined in huaweicloud sdk

        :param bucket_name: **参数解释**： OBS桶名称。 **约束限制**： 仅支持小写字母、数字、中划线（-）、英文句号（.），禁止以英文句号（.）和中划线（-）开头或结尾。 **取值范围**： 3-63个字符。 **默认取值**： 不涉及。
        :type bucket_name: str
        :param bucket_path: **参数解释**： 桶内路径，即挂载OBS桶内的指定子路径。 **约束限制**： 可以为空，为空时挂载整个桶，若有值则必须以&#39;/&#39;开头，不能包含&#39;..&#39;。 **取值范围**： 0-1024个字符。 **默认取值**： 空字符串。
        :type bucket_path: str
        :param mount_path: **参数解释**： 挂载到运行时的目录路径。 **约束限制**： 必须为/home,/mnt,/data,/tmp，或上述目录的子目录。不能包含&#39;..&#39;。不同挂载目录之间，禁止相同或存在包含关系。 **取值范围**： 2-4000个字符。 **默认取值**： 不涉及。
        :type mount_path: str
        :param read_only: **参数解释**： 是否以只读方式挂载。 **约束限制**： 不涉及。 **取值范围**： - true：以只读方式挂载。 - false：以读写方式挂载。 **默认取值**： false
        :type read_only: bool
        """
        
        

        self._bucket_name = None
        self._bucket_path = None
        self._mount_path = None
        self._read_only = None
        self.discriminator = None

        self.bucket_name = bucket_name
        if bucket_path is not None:
            self.bucket_path = bucket_path
        self.mount_path = mount_path
        if read_only is not None:
            self.read_only = read_only

    @property
    def bucket_name(self):
        r"""Gets the bucket_name of this CoreEnvironmentStorageConfigObsBucket.

        **参数解释**： OBS桶名称。 **约束限制**： 仅支持小写字母、数字、中划线（-）、英文句号（.），禁止以英文句号（.）和中划线（-）开头或结尾。 **取值范围**： 3-63个字符。 **默认取值**： 不涉及。

        :return: The bucket_name of this CoreEnvironmentStorageConfigObsBucket.
        :rtype: str
        """
        return self._bucket_name

    @bucket_name.setter
    def bucket_name(self, bucket_name):
        r"""Sets the bucket_name of this CoreEnvironmentStorageConfigObsBucket.

        **参数解释**： OBS桶名称。 **约束限制**： 仅支持小写字母、数字、中划线（-）、英文句号（.），禁止以英文句号（.）和中划线（-）开头或结尾。 **取值范围**： 3-63个字符。 **默认取值**： 不涉及。

        :param bucket_name: The bucket_name of this CoreEnvironmentStorageConfigObsBucket.
        :type bucket_name: str
        """
        self._bucket_name = bucket_name

    @property
    def bucket_path(self):
        r"""Gets the bucket_path of this CoreEnvironmentStorageConfigObsBucket.

        **参数解释**： 桶内路径，即挂载OBS桶内的指定子路径。 **约束限制**： 可以为空，为空时挂载整个桶，若有值则必须以'/'开头，不能包含'..'。 **取值范围**： 0-1024个字符。 **默认取值**： 空字符串。

        :return: The bucket_path of this CoreEnvironmentStorageConfigObsBucket.
        :rtype: str
        """
        return self._bucket_path

    @bucket_path.setter
    def bucket_path(self, bucket_path):
        r"""Sets the bucket_path of this CoreEnvironmentStorageConfigObsBucket.

        **参数解释**： 桶内路径，即挂载OBS桶内的指定子路径。 **约束限制**： 可以为空，为空时挂载整个桶，若有值则必须以'/'开头，不能包含'..'。 **取值范围**： 0-1024个字符。 **默认取值**： 空字符串。

        :param bucket_path: The bucket_path of this CoreEnvironmentStorageConfigObsBucket.
        :type bucket_path: str
        """
        self._bucket_path = bucket_path

    @property
    def mount_path(self):
        r"""Gets the mount_path of this CoreEnvironmentStorageConfigObsBucket.

        **参数解释**： 挂载到运行时的目录路径。 **约束限制**： 必须为/home,/mnt,/data,/tmp，或上述目录的子目录。不能包含'..'。不同挂载目录之间，禁止相同或存在包含关系。 **取值范围**： 2-4000个字符。 **默认取值**： 不涉及。

        :return: The mount_path of this CoreEnvironmentStorageConfigObsBucket.
        :rtype: str
        """
        return self._mount_path

    @mount_path.setter
    def mount_path(self, mount_path):
        r"""Sets the mount_path of this CoreEnvironmentStorageConfigObsBucket.

        **参数解释**： 挂载到运行时的目录路径。 **约束限制**： 必须为/home,/mnt,/data,/tmp，或上述目录的子目录。不能包含'..'。不同挂载目录之间，禁止相同或存在包含关系。 **取值范围**： 2-4000个字符。 **默认取值**： 不涉及。

        :param mount_path: The mount_path of this CoreEnvironmentStorageConfigObsBucket.
        :type mount_path: str
        """
        self._mount_path = mount_path

    @property
    def read_only(self):
        r"""Gets the read_only of this CoreEnvironmentStorageConfigObsBucket.

        **参数解释**： 是否以只读方式挂载。 **约束限制**： 不涉及。 **取值范围**： - true：以只读方式挂载。 - false：以读写方式挂载。 **默认取值**： false

        :return: The read_only of this CoreEnvironmentStorageConfigObsBucket.
        :rtype: bool
        """
        return self._read_only

    @read_only.setter
    def read_only(self, read_only):
        r"""Sets the read_only of this CoreEnvironmentStorageConfigObsBucket.

        **参数解释**： 是否以只读方式挂载。 **约束限制**： 不涉及。 **取值范围**： - true：以只读方式挂载。 - false：以读写方式挂载。 **默认取值**： false

        :param read_only: The read_only of this CoreEnvironmentStorageConfigObsBucket.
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
        if not isinstance(other, CoreEnvironmentStorageConfigObsBucket):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
