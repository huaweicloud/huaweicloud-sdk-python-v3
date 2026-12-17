# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DatastoreFlavors:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'datastore': 'ClusterDatastore',
        'supported_features': 'list[FeatureSpec]',
        'flavor_groups': 'list[InstanceTypeFlavorGroup]'
    }

    attribute_map = {
        'datastore': 'datastore',
        'supported_features': 'supported_features',
        'flavor_groups': 'flavor_groups'
    }

    def __init__(self, datastore=None, supported_features=None, flavor_groups=None):
        r"""DatastoreFlavors

        The model defined in huaweicloud sdk

        :param datastore: 
        :type datastore: :class:`huaweicloudsdkcloudtable.v3.ClusterDatastore`
        :param supported_features: **参数解释**：该引擎版本支持的 feature_map 键及其取值规则。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-64。 **默认取值**：不涉及，无特性配置时返回空数组。
        :type supported_features: list[:class:`huaweicloudsdkcloudtable.v3.FeatureSpec`]
        :param flavor_groups: **参数解释**：按节点类型分组的规格列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-16。 **默认取值**：不涉及，无匹配规格时返回空数组。
        :type flavor_groups: list[:class:`huaweicloudsdkcloudtable.v3.InstanceTypeFlavorGroup`]
        """
        
        

        self._datastore = None
        self._supported_features = None
        self._flavor_groups = None
        self.discriminator = None

        self.datastore = datastore
        self.supported_features = supported_features
        self.flavor_groups = flavor_groups

    @property
    def datastore(self):
        r"""Gets the datastore of this DatastoreFlavors.

        :return: The datastore of this DatastoreFlavors.
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ClusterDatastore`
        """
        return self._datastore

    @datastore.setter
    def datastore(self, datastore):
        r"""Sets the datastore of this DatastoreFlavors.

        :param datastore: The datastore of this DatastoreFlavors.
        :type datastore: :class:`huaweicloudsdkcloudtable.v3.ClusterDatastore`
        """
        self._datastore = datastore

    @property
    def supported_features(self):
        r"""Gets the supported_features of this DatastoreFlavors.

        **参数解释**：该引擎版本支持的 feature_map 键及其取值规则。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-64。 **默认取值**：不涉及，无特性配置时返回空数组。

        :return: The supported_features of this DatastoreFlavors.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.FeatureSpec`]
        """
        return self._supported_features

    @supported_features.setter
    def supported_features(self, supported_features):
        r"""Sets the supported_features of this DatastoreFlavors.

        **参数解释**：该引擎版本支持的 feature_map 键及其取值规则。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-64。 **默认取值**：不涉及，无特性配置时返回空数组。

        :param supported_features: The supported_features of this DatastoreFlavors.
        :type supported_features: list[:class:`huaweicloudsdkcloudtable.v3.FeatureSpec`]
        """
        self._supported_features = supported_features

    @property
    def flavor_groups(self):
        r"""Gets the flavor_groups of this DatastoreFlavors.

        **参数解释**：按节点类型分组的规格列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-16。 **默认取值**：不涉及，无匹配规格时返回空数组。

        :return: The flavor_groups of this DatastoreFlavors.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.InstanceTypeFlavorGroup`]
        """
        return self._flavor_groups

    @flavor_groups.setter
    def flavor_groups(self, flavor_groups):
        r"""Sets the flavor_groups of this DatastoreFlavors.

        **参数解释**：按节点类型分组的规格列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-16。 **默认取值**：不涉及，无匹配规格时返回空数组。

        :param flavor_groups: The flavor_groups of this DatastoreFlavors.
        :type flavor_groups: list[:class:`huaweicloudsdkcloudtable.v3.InstanceTypeFlavorGroup`]
        """
        self._flavor_groups = flavor_groups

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
        if not isinstance(other, DatastoreFlavors):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
