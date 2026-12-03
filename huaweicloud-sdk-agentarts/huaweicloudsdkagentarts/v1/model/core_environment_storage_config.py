# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreEnvironmentStorageConfig:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'sfs_turbo': 'list[CoreEnvironmentStorageConfigSfsTurbo]',
        'session_storage': 'CoreEnvironmentStorageConfigSessionStorage',
        'obs_bucket': 'list[CoreEnvironmentStorageConfigObsBucket]'
    }

    attribute_map = {
        'sfs_turbo': 'sfs_turbo',
        'session_storage': 'session_storage',
        'obs_bucket': 'obs_bucket'
    }

    def __init__(self, sfs_turbo=None, session_storage=None, obs_bucket=None):
        r"""CoreEnvironmentStorageConfig

        The model defined in huaweicloud sdk

        :param sfs_turbo: **参数解释**： SFSTurbo存储挂载配置列表。 **约束限制**： 最多支持5个SFSTurbo挂载点。 **取值范围**： 不涉及。 **默认取值**： 不涉及。
        :type sfs_turbo: list[:class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfigSfsTurbo`]
        :param session_storage: 
        :type session_storage: :class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfigSessionStorage`
        :param obs_bucket: **参数解释**： OBS桶存储挂载配置列表。 **约束限制**： 最多支持5个OBS桶，10个挂载配置（每个桶可挂载多次）。 **取值范围**： 不涉及。 **默认取值**： 不涉及。
        :type obs_bucket: list[:class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfigObsBucket`]
        """
        
        

        self._sfs_turbo = None
        self._session_storage = None
        self._obs_bucket = None
        self.discriminator = None

        if sfs_turbo is not None:
            self.sfs_turbo = sfs_turbo
        if session_storage is not None:
            self.session_storage = session_storage
        if obs_bucket is not None:
            self.obs_bucket = obs_bucket

    @property
    def sfs_turbo(self):
        r"""Gets the sfs_turbo of this CoreEnvironmentStorageConfig.

        **参数解释**： SFSTurbo存储挂载配置列表。 **约束限制**： 最多支持5个SFSTurbo挂载点。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :return: The sfs_turbo of this CoreEnvironmentStorageConfig.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfigSfsTurbo`]
        """
        return self._sfs_turbo

    @sfs_turbo.setter
    def sfs_turbo(self, sfs_turbo):
        r"""Sets the sfs_turbo of this CoreEnvironmentStorageConfig.

        **参数解释**： SFSTurbo存储挂载配置列表。 **约束限制**： 最多支持5个SFSTurbo挂载点。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :param sfs_turbo: The sfs_turbo of this CoreEnvironmentStorageConfig.
        :type sfs_turbo: list[:class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfigSfsTurbo`]
        """
        self._sfs_turbo = sfs_turbo

    @property
    def session_storage(self):
        r"""Gets the session_storage of this CoreEnvironmentStorageConfig.

        :return: The session_storage of this CoreEnvironmentStorageConfig.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfigSessionStorage`
        """
        return self._session_storage

    @session_storage.setter
    def session_storage(self, session_storage):
        r"""Sets the session_storage of this CoreEnvironmentStorageConfig.

        :param session_storage: The session_storage of this CoreEnvironmentStorageConfig.
        :type session_storage: :class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfigSessionStorage`
        """
        self._session_storage = session_storage

    @property
    def obs_bucket(self):
        r"""Gets the obs_bucket of this CoreEnvironmentStorageConfig.

        **参数解释**： OBS桶存储挂载配置列表。 **约束限制**： 最多支持5个OBS桶，10个挂载配置（每个桶可挂载多次）。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :return: The obs_bucket of this CoreEnvironmentStorageConfig.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfigObsBucket`]
        """
        return self._obs_bucket

    @obs_bucket.setter
    def obs_bucket(self, obs_bucket):
        r"""Sets the obs_bucket of this CoreEnvironmentStorageConfig.

        **参数解释**： OBS桶存储挂载配置列表。 **约束限制**： 最多支持5个OBS桶，10个挂载配置（每个桶可挂载多次）。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :param obs_bucket: The obs_bucket of this CoreEnvironmentStorageConfig.
        :type obs_bucket: list[:class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfigObsBucket`]
        """
        self._obs_bucket = obs_bucket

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
        if not isinstance(other, CoreEnvironmentStorageConfig):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
