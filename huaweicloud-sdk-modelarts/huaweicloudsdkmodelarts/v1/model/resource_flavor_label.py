# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ResourceFlavorLabel:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'os_modelarts_scope': 'str',
        'os_modelarts_flavor_baremetal': 'str',
        'os_modelarts_flavor_localdisk': 'str',
        'os_modelarts_region': 'str',
        'os_modelarts_flavor_x_parameter_plane': 'str'
    }

    attribute_map = {
        'os_modelarts_scope': 'os.modelarts/scope',
        'os_modelarts_flavor_baremetal': 'os.modelarts.flavor/baremetal',
        'os_modelarts_flavor_localdisk': 'os.modelarts.flavor/localdisk',
        'os_modelarts_region': 'os.modelarts/region',
        'os_modelarts_flavor_x_parameter_plane': 'os.modelarts.flavor/XParameterPlane'
    }

    def __init__(self, os_modelarts_scope=None, os_modelarts_flavor_baremetal=None, os_modelarts_flavor_localdisk=None, os_modelarts_region=None, os_modelarts_flavor_x_parameter_plane=None):
        r"""ResourceFlavorLabel

        The model defined in huaweicloud sdk

        :param os_modelarts_scope: **参数解释**：资源规格支持作业类型，以“.”分割。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type os_modelarts_scope: str
        :param os_modelarts_flavor_baremetal: **参数解释**：裸金属规格标志。true表示该规格是裸金属规格。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type os_modelarts_flavor_baremetal: str
        :param os_modelarts_flavor_localdisk: **参数解释**：是否含有本地盘标志。true表示该规格含有本地盘。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type os_modelarts_flavor_localdisk: str
        :param os_modelarts_region: **参数解释**：资源所属region。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type os_modelarts_region: str
        :param os_modelarts_flavor_x_parameter_plane: **参数解释**：该资源规格创建的节点间支持的跨参数面方案。 **约束限制**：不涉及。 **取值范围**：可选值如下： - tongtu：启用通途（SoftUB）协议实现跨物理集群之间的参数面数据传输。 **默认取值**：不涉及。
        :type os_modelarts_flavor_x_parameter_plane: str
        """
        
        

        self._os_modelarts_scope = None
        self._os_modelarts_flavor_baremetal = None
        self._os_modelarts_flavor_localdisk = None
        self._os_modelarts_region = None
        self._os_modelarts_flavor_x_parameter_plane = None
        self.discriminator = None

        self.os_modelarts_scope = os_modelarts_scope
        if os_modelarts_flavor_baremetal is not None:
            self.os_modelarts_flavor_baremetal = os_modelarts_flavor_baremetal
        if os_modelarts_flavor_localdisk is not None:
            self.os_modelarts_flavor_localdisk = os_modelarts_flavor_localdisk
        if os_modelarts_region is not None:
            self.os_modelarts_region = os_modelarts_region
        if os_modelarts_flavor_x_parameter_plane is not None:
            self.os_modelarts_flavor_x_parameter_plane = os_modelarts_flavor_x_parameter_plane

    @property
    def os_modelarts_scope(self):
        r"""Gets the os_modelarts_scope of this ResourceFlavorLabel.

        **参数解释**：资源规格支持作业类型，以“.”分割。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The os_modelarts_scope of this ResourceFlavorLabel.
        :rtype: str
        """
        return self._os_modelarts_scope

    @os_modelarts_scope.setter
    def os_modelarts_scope(self, os_modelarts_scope):
        r"""Sets the os_modelarts_scope of this ResourceFlavorLabel.

        **参数解释**：资源规格支持作业类型，以“.”分割。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param os_modelarts_scope: The os_modelarts_scope of this ResourceFlavorLabel.
        :type os_modelarts_scope: str
        """
        self._os_modelarts_scope = os_modelarts_scope

    @property
    def os_modelarts_flavor_baremetal(self):
        r"""Gets the os_modelarts_flavor_baremetal of this ResourceFlavorLabel.

        **参数解释**：裸金属规格标志。true表示该规格是裸金属规格。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The os_modelarts_flavor_baremetal of this ResourceFlavorLabel.
        :rtype: str
        """
        return self._os_modelarts_flavor_baremetal

    @os_modelarts_flavor_baremetal.setter
    def os_modelarts_flavor_baremetal(self, os_modelarts_flavor_baremetal):
        r"""Sets the os_modelarts_flavor_baremetal of this ResourceFlavorLabel.

        **参数解释**：裸金属规格标志。true表示该规格是裸金属规格。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param os_modelarts_flavor_baremetal: The os_modelarts_flavor_baremetal of this ResourceFlavorLabel.
        :type os_modelarts_flavor_baremetal: str
        """
        self._os_modelarts_flavor_baremetal = os_modelarts_flavor_baremetal

    @property
    def os_modelarts_flavor_localdisk(self):
        r"""Gets the os_modelarts_flavor_localdisk of this ResourceFlavorLabel.

        **参数解释**：是否含有本地盘标志。true表示该规格含有本地盘。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The os_modelarts_flavor_localdisk of this ResourceFlavorLabel.
        :rtype: str
        """
        return self._os_modelarts_flavor_localdisk

    @os_modelarts_flavor_localdisk.setter
    def os_modelarts_flavor_localdisk(self, os_modelarts_flavor_localdisk):
        r"""Sets the os_modelarts_flavor_localdisk of this ResourceFlavorLabel.

        **参数解释**：是否含有本地盘标志。true表示该规格含有本地盘。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param os_modelarts_flavor_localdisk: The os_modelarts_flavor_localdisk of this ResourceFlavorLabel.
        :type os_modelarts_flavor_localdisk: str
        """
        self._os_modelarts_flavor_localdisk = os_modelarts_flavor_localdisk

    @property
    def os_modelarts_region(self):
        r"""Gets the os_modelarts_region of this ResourceFlavorLabel.

        **参数解释**：资源所属region。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The os_modelarts_region of this ResourceFlavorLabel.
        :rtype: str
        """
        return self._os_modelarts_region

    @os_modelarts_region.setter
    def os_modelarts_region(self, os_modelarts_region):
        r"""Sets the os_modelarts_region of this ResourceFlavorLabel.

        **参数解释**：资源所属region。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param os_modelarts_region: The os_modelarts_region of this ResourceFlavorLabel.
        :type os_modelarts_region: str
        """
        self._os_modelarts_region = os_modelarts_region

    @property
    def os_modelarts_flavor_x_parameter_plane(self):
        r"""Gets the os_modelarts_flavor_x_parameter_plane of this ResourceFlavorLabel.

        **参数解释**：该资源规格创建的节点间支持的跨参数面方案。 **约束限制**：不涉及。 **取值范围**：可选值如下： - tongtu：启用通途（SoftUB）协议实现跨物理集群之间的参数面数据传输。 **默认取值**：不涉及。

        :return: The os_modelarts_flavor_x_parameter_plane of this ResourceFlavorLabel.
        :rtype: str
        """
        return self._os_modelarts_flavor_x_parameter_plane

    @os_modelarts_flavor_x_parameter_plane.setter
    def os_modelarts_flavor_x_parameter_plane(self, os_modelarts_flavor_x_parameter_plane):
        r"""Sets the os_modelarts_flavor_x_parameter_plane of this ResourceFlavorLabel.

        **参数解释**：该资源规格创建的节点间支持的跨参数面方案。 **约束限制**：不涉及。 **取值范围**：可选值如下： - tongtu：启用通途（SoftUB）协议实现跨物理集群之间的参数面数据传输。 **默认取值**：不涉及。

        :param os_modelarts_flavor_x_parameter_plane: The os_modelarts_flavor_x_parameter_plane of this ResourceFlavorLabel.
        :type os_modelarts_flavor_x_parameter_plane: str
        """
        self._os_modelarts_flavor_x_parameter_plane = os_modelarts_flavor_x_parameter_plane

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
        if not isinstance(other, ResourceFlavorLabel):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
