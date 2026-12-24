# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ReinstallServerConfig:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'user_tags': 'list[UserTag]',
        'enabled_ces_monitoring': 'bool',
        'root_volume': 'ReinstallVolumeSpec'
    }

    attribute_map = {
        'user_tags': 'userTags',
        'enabled_ces_monitoring': 'enabledCESMonitoring',
        'root_volume': 'rootVolume'
    }

    def __init__(self, user_tags=None, enabled_ces_monitoring=None, root_volume=None):
        r"""ReinstallServerConfig

        The model defined in huaweicloud sdk

        :param user_tags: **参数解释**： 云服务器标签（资源标签），键必须唯一，CCE支持的最大用户自定义标签数量依region而定，自定义标签数上限为8个。 **约束限制**： 不涉及 
        :type user_tags: list[:class:`huaweicloudsdkcce.v3.UserTag`]
        :param enabled_ces_monitoring: **参数解释**： 是否开启云监控（CES）。开启后，节点安装完成时将自动安装 CES Agent，用户可在 CES 控制台查看主机监控指标和告警。  **约束限制**： - 该配置仅在镜像已内置 UniAgent 时生效。部分公共镜像已内置，[例如 Huawei Cloud EulerOS 2.0、Ubuntu 22.04 等，](tag:hws,hws_hk)私有镜像需用户自行内置。 - 对于自定义节点池，重置或纳管节点时该参数不生效，节点将自动继承节点池配置中的对应设置。  **取值范围**： - true：开启 CES 监控 - false：关闭 CES 监控  **默认取值**： false
        :type enabled_ces_monitoring: bool
        :param root_volume: 
        :type root_volume: :class:`huaweicloudsdkcce.v3.ReinstallVolumeSpec`
        """
        
        

        self._user_tags = None
        self._enabled_ces_monitoring = None
        self._root_volume = None
        self.discriminator = None

        if user_tags is not None:
            self.user_tags = user_tags
        if enabled_ces_monitoring is not None:
            self.enabled_ces_monitoring = enabled_ces_monitoring
        if root_volume is not None:
            self.root_volume = root_volume

    @property
    def user_tags(self):
        r"""Gets the user_tags of this ReinstallServerConfig.

        **参数解释**： 云服务器标签（资源标签），键必须唯一，CCE支持的最大用户自定义标签数量依region而定，自定义标签数上限为8个。 **约束限制**： 不涉及 

        :return: The user_tags of this ReinstallServerConfig.
        :rtype: list[:class:`huaweicloudsdkcce.v3.UserTag`]
        """
        return self._user_tags

    @user_tags.setter
    def user_tags(self, user_tags):
        r"""Sets the user_tags of this ReinstallServerConfig.

        **参数解释**： 云服务器标签（资源标签），键必须唯一，CCE支持的最大用户自定义标签数量依region而定，自定义标签数上限为8个。 **约束限制**： 不涉及 

        :param user_tags: The user_tags of this ReinstallServerConfig.
        :type user_tags: list[:class:`huaweicloudsdkcce.v3.UserTag`]
        """
        self._user_tags = user_tags

    @property
    def enabled_ces_monitoring(self):
        r"""Gets the enabled_ces_monitoring of this ReinstallServerConfig.

        **参数解释**： 是否开启云监控（CES）。开启后，节点安装完成时将自动安装 CES Agent，用户可在 CES 控制台查看主机监控指标和告警。  **约束限制**： - 该配置仅在镜像已内置 UniAgent 时生效。部分公共镜像已内置，[例如 Huawei Cloud EulerOS 2.0、Ubuntu 22.04 等，](tag:hws,hws_hk)私有镜像需用户自行内置。 - 对于自定义节点池，重置或纳管节点时该参数不生效，节点将自动继承节点池配置中的对应设置。  **取值范围**： - true：开启 CES 监控 - false：关闭 CES 监控  **默认取值**： false

        :return: The enabled_ces_monitoring of this ReinstallServerConfig.
        :rtype: bool
        """
        return self._enabled_ces_monitoring

    @enabled_ces_monitoring.setter
    def enabled_ces_monitoring(self, enabled_ces_monitoring):
        r"""Sets the enabled_ces_monitoring of this ReinstallServerConfig.

        **参数解释**： 是否开启云监控（CES）。开启后，节点安装完成时将自动安装 CES Agent，用户可在 CES 控制台查看主机监控指标和告警。  **约束限制**： - 该配置仅在镜像已内置 UniAgent 时生效。部分公共镜像已内置，[例如 Huawei Cloud EulerOS 2.0、Ubuntu 22.04 等，](tag:hws,hws_hk)私有镜像需用户自行内置。 - 对于自定义节点池，重置或纳管节点时该参数不生效，节点将自动继承节点池配置中的对应设置。  **取值范围**： - true：开启 CES 监控 - false：关闭 CES 监控  **默认取值**： false

        :param enabled_ces_monitoring: The enabled_ces_monitoring of this ReinstallServerConfig.
        :type enabled_ces_monitoring: bool
        """
        self._enabled_ces_monitoring = enabled_ces_monitoring

    @property
    def root_volume(self):
        r"""Gets the root_volume of this ReinstallServerConfig.

        :return: The root_volume of this ReinstallServerConfig.
        :rtype: :class:`huaweicloudsdkcce.v3.ReinstallVolumeSpec`
        """
        return self._root_volume

    @root_volume.setter
    def root_volume(self, root_volume):
        r"""Sets the root_volume of this ReinstallServerConfig.

        :param root_volume: The root_volume of this ReinstallServerConfig.
        :type root_volume: :class:`huaweicloudsdkcce.v3.ReinstallVolumeSpec`
        """
        self._root_volume = root_volume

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
        if not isinstance(other, ReinstallServerConfig):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
