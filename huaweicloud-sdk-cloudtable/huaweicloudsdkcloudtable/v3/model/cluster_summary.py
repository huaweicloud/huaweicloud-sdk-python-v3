# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ClusterSummary:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cluster_id': 'str',
        'cluster_name': 'str',
        'cluster_alias': 'str',
        'actions': 'list[str]',
        'actions_count': 'list[str]',
        'tags': 'list[ResourceTag]',
        'status': 'str',
        'datastore': 'ClusterDatastore',
        'availability_zone': 'str',
        'created_at': 'str'
    }

    attribute_map = {
        'cluster_id': 'cluster_id',
        'cluster_name': 'cluster_name',
        'cluster_alias': 'cluster_alias',
        'actions': 'actions',
        'actions_count': 'actions_count',
        'tags': 'tags',
        'status': 'status',
        'datastore': 'datastore',
        'availability_zone': 'availability_zone',
        'created_at': 'created_at'
    }

    def __init__(self, cluster_id=None, cluster_name=None, cluster_alias=None, actions=None, actions_count=None, tags=None, status=None, datastore=None, availability_zone=None, created_at=None):
        r"""ClusterSummary

        The model defined in huaweicloud sdk

        :param cluster_id: **参数解释**：集群ID。 **取值范围**：只能由英文字母、数字及“-”组成，且长度为1-64个字符。
        :type cluster_id: str
        :param cluster_name: **参数解释**：集群名称。 **取值范围**：只能由英文字母、数字及“-”组成，以英文字母开头，且长度为4-32个字符。
        :type cluster_name: str
        :param cluster_alias: **参数解释**：集群别名。 **取值范围**：只能由英文字母、数字及“-”组成，以英文字母开头，且长度为4-32个字符。未设置别名时不返回该字段。
        :type cluster_alias: str
        :param actions: **参数解释**：集群当前正在执行的动作，或最近一次失败后尚未清除的失败记录，用于判断集群是否处于变更中。 **取值范围**： - ADD_DISK：正在为集群增加磁盘（仅StarRocks支持） - RESIZING_DISK：正在扩容已有磁盘的容量 - RESIZING_FLAVOR：正在变更节点规格 - GROWING：正在扩容节点 - GROWING_CLUSTER_RESOURCES：正在创建冷热分离所需的资源 - SCALE_INING：正在缩容节点 - SHRINKING：缩容后正在进行数据迁移 - VIRTUAL_CLUSTER_UPDATING：正在变更虚拟集群配置（ClickHouse、Doris） - COPIER_TASK_EXECUTING：正在执行数据迁移任务（ClickHouse副本搬运） - MODIFY_MOVE_FACTOR：正在修改ClickHouse副本迁移系数 - DORIS_MODIFY_SETTING：正在修改Doris集群参数 - BACKING_UP_SNAPSHOT：正在创建备份 - RESTORING_SNAPSHOT：正在从备份恢复数据 - CREATING_CATALOG_CONNECT：正在创建外部Catalog连接 - DELETING_CATALOG_CONNECT：正在删除外部Catalog连接 - STORAGE_OPERATING：正在执行磁盘挂载、卸载等存储操作 - REBOOTING：正在重启节点 - RESTART_INSTANCE_ACTION：正在重启单个实例 - CREATING：集群仍在创建过程中 - ADD_DISK_FAILED：增加磁盘失败 - RESIZING_DISK_FAILURE：磁盘扩容失败 - RESIZING_FLAVOR_FAILURE：规格变更失败 - GROWING_CLUSTER_RESOURCES_FAILURE：冷热分离资源创建失败 - VIRTUAL_CLUSTER_UPDATING_FAILURE：虚拟集群配置变更失败 - MODIFY_MOVE_FACTOR_FAILED：副本迁移系数修改失败 - RESTART_INSTANCE_FAILURE：实例重启失败 - SHRINKING_FAILED：缩容或数据迁移失败 - CLUSTER_CREATE_ECS_FAILED：集群创建时ECS资源创建失败 - CLUSTER_CREATE_OBS_FAILED：集群创建时OBS资源创建失败 - CLUSTER_CREATE_PORT_FAILED：集群创建时端口申请失败 - CLUSTER_CREATE_SERVER_GROUP_FAILED：集群创建时云服务器组创建失败  无进行中动作且无失败记录时返回空数组。
        :type actions: list[str]
        :param actions_count: **参数解释**：最近一次规格变更或容量变更成功/失败的节点数。 **取值范围**：数组元素格式为：成功节点数,失败节点数，例如3,1表示成功3个节点、失败1个节点。仅当actions中包含RESIZING_FLAVOR_FAILURE或RESIZING_DISK_FAILURE时，该记录才有实际展示意义。未发生过变更或重新尝试变更成功返回空数组。
        :type actions_count: list[str]
        :param tags: **参数解释**：集群的标签列表。 **取值范围**：数组元素为标签键值对，见ResourceTag。无标签时返回空数组。
        :type tags: list[:class:`huaweicloudsdkcloudtable.v3.ResourceTag`]
        :param status: **参数解释**：集群状态。 **取值范围**： - ACTIVE：运行中 - BUILD：创建中 - DELETE：已删除 - DOWN：不可用 - ERROR：异常 - PENDING_DELETE：删除中 - PENDING_UPDATE：变更中 - UNKNOWN：状态未知
        :type status: str
        :param datastore: 
        :type datastore: :class:`huaweicloudsdkcloudtable.v3.ClusterDatastore`
        :param availability_zone: **参数解释**：可用区编码。 **取值范围**：不涉及
        :type availability_zone: str
        :param created_at: **参数解释**：集群创建时间。 **取值范围**：符合yyyy-MM-dd&#39;T&#39;HH:mm:ss格式的时间字符串。
        :type created_at: str
        """
        
        

        self._cluster_id = None
        self._cluster_name = None
        self._cluster_alias = None
        self._actions = None
        self._actions_count = None
        self._tags = None
        self._status = None
        self._datastore = None
        self._availability_zone = None
        self._created_at = None
        self.discriminator = None

        self.cluster_id = cluster_id
        self.cluster_name = cluster_name
        if cluster_alias is not None:
            self.cluster_alias = cluster_alias
        self.actions = actions
        self.actions_count = actions_count
        self.tags = tags
        self.status = status
        self.datastore = datastore
        if availability_zone is not None:
            self.availability_zone = availability_zone
        if created_at is not None:
            self.created_at = created_at

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ClusterSummary.

        **参数解释**：集群ID。 **取值范围**：只能由英文字母、数字及“-”组成，且长度为1-64个字符。

        :return: The cluster_id of this ClusterSummary.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ClusterSummary.

        **参数解释**：集群ID。 **取值范围**：只能由英文字母、数字及“-”组成，且长度为1-64个字符。

        :param cluster_id: The cluster_id of this ClusterSummary.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def cluster_name(self):
        r"""Gets the cluster_name of this ClusterSummary.

        **参数解释**：集群名称。 **取值范围**：只能由英文字母、数字及“-”组成，以英文字母开头，且长度为4-32个字符。

        :return: The cluster_name of this ClusterSummary.
        :rtype: str
        """
        return self._cluster_name

    @cluster_name.setter
    def cluster_name(self, cluster_name):
        r"""Sets the cluster_name of this ClusterSummary.

        **参数解释**：集群名称。 **取值范围**：只能由英文字母、数字及“-”组成，以英文字母开头，且长度为4-32个字符。

        :param cluster_name: The cluster_name of this ClusterSummary.
        :type cluster_name: str
        """
        self._cluster_name = cluster_name

    @property
    def cluster_alias(self):
        r"""Gets the cluster_alias of this ClusterSummary.

        **参数解释**：集群别名。 **取值范围**：只能由英文字母、数字及“-”组成，以英文字母开头，且长度为4-32个字符。未设置别名时不返回该字段。

        :return: The cluster_alias of this ClusterSummary.
        :rtype: str
        """
        return self._cluster_alias

    @cluster_alias.setter
    def cluster_alias(self, cluster_alias):
        r"""Sets the cluster_alias of this ClusterSummary.

        **参数解释**：集群别名。 **取值范围**：只能由英文字母、数字及“-”组成，以英文字母开头，且长度为4-32个字符。未设置别名时不返回该字段。

        :param cluster_alias: The cluster_alias of this ClusterSummary.
        :type cluster_alias: str
        """
        self._cluster_alias = cluster_alias

    @property
    def actions(self):
        r"""Gets the actions of this ClusterSummary.

        **参数解释**：集群当前正在执行的动作，或最近一次失败后尚未清除的失败记录，用于判断集群是否处于变更中。 **取值范围**： - ADD_DISK：正在为集群增加磁盘（仅StarRocks支持） - RESIZING_DISK：正在扩容已有磁盘的容量 - RESIZING_FLAVOR：正在变更节点规格 - GROWING：正在扩容节点 - GROWING_CLUSTER_RESOURCES：正在创建冷热分离所需的资源 - SCALE_INING：正在缩容节点 - SHRINKING：缩容后正在进行数据迁移 - VIRTUAL_CLUSTER_UPDATING：正在变更虚拟集群配置（ClickHouse、Doris） - COPIER_TASK_EXECUTING：正在执行数据迁移任务（ClickHouse副本搬运） - MODIFY_MOVE_FACTOR：正在修改ClickHouse副本迁移系数 - DORIS_MODIFY_SETTING：正在修改Doris集群参数 - BACKING_UP_SNAPSHOT：正在创建备份 - RESTORING_SNAPSHOT：正在从备份恢复数据 - CREATING_CATALOG_CONNECT：正在创建外部Catalog连接 - DELETING_CATALOG_CONNECT：正在删除外部Catalog连接 - STORAGE_OPERATING：正在执行磁盘挂载、卸载等存储操作 - REBOOTING：正在重启节点 - RESTART_INSTANCE_ACTION：正在重启单个实例 - CREATING：集群仍在创建过程中 - ADD_DISK_FAILED：增加磁盘失败 - RESIZING_DISK_FAILURE：磁盘扩容失败 - RESIZING_FLAVOR_FAILURE：规格变更失败 - GROWING_CLUSTER_RESOURCES_FAILURE：冷热分离资源创建失败 - VIRTUAL_CLUSTER_UPDATING_FAILURE：虚拟集群配置变更失败 - MODIFY_MOVE_FACTOR_FAILED：副本迁移系数修改失败 - RESTART_INSTANCE_FAILURE：实例重启失败 - SHRINKING_FAILED：缩容或数据迁移失败 - CLUSTER_CREATE_ECS_FAILED：集群创建时ECS资源创建失败 - CLUSTER_CREATE_OBS_FAILED：集群创建时OBS资源创建失败 - CLUSTER_CREATE_PORT_FAILED：集群创建时端口申请失败 - CLUSTER_CREATE_SERVER_GROUP_FAILED：集群创建时云服务器组创建失败  无进行中动作且无失败记录时返回空数组。

        :return: The actions of this ClusterSummary.
        :rtype: list[str]
        """
        return self._actions

    @actions.setter
    def actions(self, actions):
        r"""Sets the actions of this ClusterSummary.

        **参数解释**：集群当前正在执行的动作，或最近一次失败后尚未清除的失败记录，用于判断集群是否处于变更中。 **取值范围**： - ADD_DISK：正在为集群增加磁盘（仅StarRocks支持） - RESIZING_DISK：正在扩容已有磁盘的容量 - RESIZING_FLAVOR：正在变更节点规格 - GROWING：正在扩容节点 - GROWING_CLUSTER_RESOURCES：正在创建冷热分离所需的资源 - SCALE_INING：正在缩容节点 - SHRINKING：缩容后正在进行数据迁移 - VIRTUAL_CLUSTER_UPDATING：正在变更虚拟集群配置（ClickHouse、Doris） - COPIER_TASK_EXECUTING：正在执行数据迁移任务（ClickHouse副本搬运） - MODIFY_MOVE_FACTOR：正在修改ClickHouse副本迁移系数 - DORIS_MODIFY_SETTING：正在修改Doris集群参数 - BACKING_UP_SNAPSHOT：正在创建备份 - RESTORING_SNAPSHOT：正在从备份恢复数据 - CREATING_CATALOG_CONNECT：正在创建外部Catalog连接 - DELETING_CATALOG_CONNECT：正在删除外部Catalog连接 - STORAGE_OPERATING：正在执行磁盘挂载、卸载等存储操作 - REBOOTING：正在重启节点 - RESTART_INSTANCE_ACTION：正在重启单个实例 - CREATING：集群仍在创建过程中 - ADD_DISK_FAILED：增加磁盘失败 - RESIZING_DISK_FAILURE：磁盘扩容失败 - RESIZING_FLAVOR_FAILURE：规格变更失败 - GROWING_CLUSTER_RESOURCES_FAILURE：冷热分离资源创建失败 - VIRTUAL_CLUSTER_UPDATING_FAILURE：虚拟集群配置变更失败 - MODIFY_MOVE_FACTOR_FAILED：副本迁移系数修改失败 - RESTART_INSTANCE_FAILURE：实例重启失败 - SHRINKING_FAILED：缩容或数据迁移失败 - CLUSTER_CREATE_ECS_FAILED：集群创建时ECS资源创建失败 - CLUSTER_CREATE_OBS_FAILED：集群创建时OBS资源创建失败 - CLUSTER_CREATE_PORT_FAILED：集群创建时端口申请失败 - CLUSTER_CREATE_SERVER_GROUP_FAILED：集群创建时云服务器组创建失败  无进行中动作且无失败记录时返回空数组。

        :param actions: The actions of this ClusterSummary.
        :type actions: list[str]
        """
        self._actions = actions

    @property
    def actions_count(self):
        r"""Gets the actions_count of this ClusterSummary.

        **参数解释**：最近一次规格变更或容量变更成功/失败的节点数。 **取值范围**：数组元素格式为：成功节点数,失败节点数，例如3,1表示成功3个节点、失败1个节点。仅当actions中包含RESIZING_FLAVOR_FAILURE或RESIZING_DISK_FAILURE时，该记录才有实际展示意义。未发生过变更或重新尝试变更成功返回空数组。

        :return: The actions_count of this ClusterSummary.
        :rtype: list[str]
        """
        return self._actions_count

    @actions_count.setter
    def actions_count(self, actions_count):
        r"""Sets the actions_count of this ClusterSummary.

        **参数解释**：最近一次规格变更或容量变更成功/失败的节点数。 **取值范围**：数组元素格式为：成功节点数,失败节点数，例如3,1表示成功3个节点、失败1个节点。仅当actions中包含RESIZING_FLAVOR_FAILURE或RESIZING_DISK_FAILURE时，该记录才有实际展示意义。未发生过变更或重新尝试变更成功返回空数组。

        :param actions_count: The actions_count of this ClusterSummary.
        :type actions_count: list[str]
        """
        self._actions_count = actions_count

    @property
    def tags(self):
        r"""Gets the tags of this ClusterSummary.

        **参数解释**：集群的标签列表。 **取值范围**：数组元素为标签键值对，见ResourceTag。无标签时返回空数组。

        :return: The tags of this ClusterSummary.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.ResourceTag`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this ClusterSummary.

        **参数解释**：集群的标签列表。 **取值范围**：数组元素为标签键值对，见ResourceTag。无标签时返回空数组。

        :param tags: The tags of this ClusterSummary.
        :type tags: list[:class:`huaweicloudsdkcloudtable.v3.ResourceTag`]
        """
        self._tags = tags

    @property
    def status(self):
        r"""Gets the status of this ClusterSummary.

        **参数解释**：集群状态。 **取值范围**： - ACTIVE：运行中 - BUILD：创建中 - DELETE：已删除 - DOWN：不可用 - ERROR：异常 - PENDING_DELETE：删除中 - PENDING_UPDATE：变更中 - UNKNOWN：状态未知

        :return: The status of this ClusterSummary.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ClusterSummary.

        **参数解释**：集群状态。 **取值范围**： - ACTIVE：运行中 - BUILD：创建中 - DELETE：已删除 - DOWN：不可用 - ERROR：异常 - PENDING_DELETE：删除中 - PENDING_UPDATE：变更中 - UNKNOWN：状态未知

        :param status: The status of this ClusterSummary.
        :type status: str
        """
        self._status = status

    @property
    def datastore(self):
        r"""Gets the datastore of this ClusterSummary.

        :return: The datastore of this ClusterSummary.
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ClusterDatastore`
        """
        return self._datastore

    @datastore.setter
    def datastore(self, datastore):
        r"""Sets the datastore of this ClusterSummary.

        :param datastore: The datastore of this ClusterSummary.
        :type datastore: :class:`huaweicloudsdkcloudtable.v3.ClusterDatastore`
        """
        self._datastore = datastore

    @property
    def availability_zone(self):
        r"""Gets the availability_zone of this ClusterSummary.

        **参数解释**：可用区编码。 **取值范围**：不涉及

        :return: The availability_zone of this ClusterSummary.
        :rtype: str
        """
        return self._availability_zone

    @availability_zone.setter
    def availability_zone(self, availability_zone):
        r"""Sets the availability_zone of this ClusterSummary.

        **参数解释**：可用区编码。 **取值范围**：不涉及

        :param availability_zone: The availability_zone of this ClusterSummary.
        :type availability_zone: str
        """
        self._availability_zone = availability_zone

    @property
    def created_at(self):
        r"""Gets the created_at of this ClusterSummary.

        **参数解释**：集群创建时间。 **取值范围**：符合yyyy-MM-dd'T'HH:mm:ss格式的时间字符串。

        :return: The created_at of this ClusterSummary.
        :rtype: str
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ClusterSummary.

        **参数解释**：集群创建时间。 **取值范围**：符合yyyy-MM-dd'T'HH:mm:ss格式的时间字符串。

        :param created_at: The created_at of this ClusterSummary.
        :type created_at: str
        """
        self._created_at = created_at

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
        if not isinstance(other, ClusterSummary):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
