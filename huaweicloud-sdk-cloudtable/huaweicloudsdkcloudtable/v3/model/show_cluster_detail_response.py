# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowClusterDetailResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'actions': 'list[str]',
        'actions_count': 'list[str]',
        'tags': 'list[ResourceTag]',
        'cluster_id': 'str',
        'cluster_name': 'str',
        'cluster_alias': 'str',
        'status': 'str',
        'datastore': 'ClusterDatastore',
        'availability_zone': 'str',
        'created_at': 'str',
        'updated_at': 'str',
        'vpc_id': 'str',
        'subnet_id': 'str',
        'security_group_id': 'str',
        'x_request_id': 'str'
    }

    attribute_map = {
        'actions': 'actions',
        'actions_count': 'actions_count',
        'tags': 'tags',
        'cluster_id': 'cluster_id',
        'cluster_name': 'cluster_name',
        'cluster_alias': 'cluster_alias',
        'status': 'status',
        'datastore': 'datastore',
        'availability_zone': 'availability_zone',
        'created_at': 'created_at',
        'updated_at': 'updated_at',
        'vpc_id': 'vpc_id',
        'subnet_id': 'subnet_id',
        'security_group_id': 'security_group_id',
        'x_request_id': 'X-Request-Id'
    }

    def __init__(self, actions=None, actions_count=None, tags=None, cluster_id=None, cluster_name=None, cluster_alias=None, status=None, datastore=None, availability_zone=None, created_at=None, updated_at=None, vpc_id=None, subnet_id=None, security_group_id=None, x_request_id=None):
        r"""ShowClusterDetailResponse

        The model defined in huaweicloud sdk

        :param actions: **参数解释**：集群当前正在执行的动作，或最近一次失败后尚未清除的失败记录，用于判断集群是否处于变更中。 **约束限制**：不涉及。 **取值范围**： - ADD_DISK：正在为集群增加磁盘（仅 StarRocks 支持）。 - RESIZING_DISK：正在扩容已有磁盘的容量。 - RESIZING_FLAVOR：正在变更节点规格。 - GROWING：正在扩容节点。 - GROWING_CLUSTER_RESOURCES：正在创建冷热分离所需的资源。 - SCALE_INING：正在缩容节点。 - SHRINKING：缩容后正在进行数据迁移。 - VIRTUAL_CLUSTER_UPDATING：正在变更虚拟集群配置（ClickHouse、Doris）。 - COPIER_TASK_EXECUTING：正在执行数据迁移任务（ClickHouse 副本搬运）。 - MODIFY_MOVE_FACTOR：正在修改 ClickHouse 副本迁移系数。 - DORIS_MODIFY_SETTING：正在修改 Doris 集群参数。 - BACKING_UP_SNAPSHOT：正在创建备份。 - RESTORING_SNAPSHOT：正在从备份恢复数据。 - CREATING_CATALOG_CONNECT：正在创建 StarRocks 外部 Catalog 连接。 - DELETING_CATALOG_CONNECT：正在删除 StarRocks 外部 Catalog 连接。 - STORAGE_OPERATING：正在执行磁盘挂载、卸载等存储操作。 - REBOOTING：正在重启节点。 - RESTART_INSTANCE_ACTION：正在重启单个实例。 - CREATING：集群仍在创建过程中。 - ADD_DISK_FAILED：上一次增加磁盘失败，记录未清除。 - RESIZING_DISK_FAILURE：上一次磁盘扩容失败，记录未清除。 - RESIZING_FLAVOR_FAILURE：上一次规格变更失败，记录未清除。 - GROWING_CLUSTER_RESOURCES_FAILURE：上一次冷热分离资源创建失败，记录未清除。 - VIRTUAL_CLUSTER_UPDATING_FAILURE：上一次虚拟集群配置变更失败，记录未清除。 - MODIFY_MOVE_FACTOR_FAILED：上一次副本迁移系数修改失败，记录未清除。 - STORAGE_ACTION_FAILED：上一次存储操作失败，记录未清除。 - RESTART_INSTANCE_FAILURE：上一次实例重启失败，记录未清除。 - SHRINKING_FAILED：上一次缩容或数据迁移失败，记录未清除。 - CLUSTER_CREATE_ECS_FAILED：集群创建时 ECS 资源创建失败。 - CLUSTER_CREATE_OBS_FAILED：集群创建时 OBS 资源创建失败。 - CLUSTER_CREATE_PORT_FAILED：集群创建时端口申请失败。 - CLUSTER_CREATE_SERVER_GROUP_FAILED：集群创建时云服务器组创建失败。 **默认取值**：不涉及。
        :type actions: list[str]
        :param actions_count: **参数解释**：最近一次规格变更或容量变更的结果记录，用于提示变更失败的节点数量。 **约束限制**：不涉及。 **取值范围**：数组元素格式为「成功节点数,失败节点数」，例如 3,1 表示成功 3 个节点、失败 1 个节点； 仅当 actions 中包含 RESIZING_FLAVOR_FAILURE 或 RESIZING_DISK_FAILURE 时该记录才有实际展示意义； - 未发生过变更或记录已清理时返回空数组。 **默认取值**：不涉及。
        :type actions_count: list[str]
        :param tags: **参数解释**：集群的标签列表。 **约束限制**：不涉及。 **取值范围**：数组元素为标签键值对，见 ResourceTag；无标签时返回空数组。 **默认取值**：不涉及。
        :type tags: list[:class:`huaweicloudsdkcloudtable.v3.ResourceTag`]
        :param cluster_id: **参数解释**：集群ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type cluster_id: str
        :param cluster_name: **参数解释**：集群名称。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type cluster_name: str
        :param cluster_alias: **参数解释**：集群别名，用于控制台展示。 **约束限制**：不涉及。 **取值范围**：长度 4-32 个字符，以字母开头，只允许字母、数字与连字符；集群未设置别名时不返回该字段。 **默认取值**：不涉及。
        :type cluster_alias: str
        :param status: **参数解释**：集群状态。 **约束限制**：不涉及。 **取值范围**：ACTIVE（运行中）、BUILD（创建中）、DELETE（已删除）、DOWN（不可用）、ERROR（异常）、PENDING_DELETE（删除中）、 PENDING_UPDATE（变更中）、UNKNOWN（状态未知）。 **默认取值**：不涉及。
        :type status: str
        :param datastore: 
        :type datastore: :class:`huaweicloudsdkcloudtable.v3.ClusterDatastore`
        :param availability_zone: **参数解释**：集群所在可用区。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符，取值见可用区查询接口。 **默认取值**：不涉及。
        :type availability_zone: str
        :param created_at: **参数解释**：集群创建时间。 **约束限制**：不涉及。 **取值范围**：符合 yyyy-MM-dd&#39;T&#39;HH:mm:ss 格式的时间字符串。 **默认取值**：不涉及。
        :type created_at: str
        :param updated_at: **参数解释**：集群最近更新时间。 **约束限制**：不涉及。 **取值范围**：符合 yyyy-MM-dd&#39;T&#39;HH:mm:ss 格式的时间字符串。 **默认取值**：不涉及，无更新记录时取创建时间。
        :type updated_at: str
        :param vpc_id: **参数解释**：虚拟私有云ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type vpc_id: str
        :param subnet_id: **参数解释**：子网ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type subnet_id: str
        :param security_group_id: **参数解释**：安全组ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type security_group_id: str
        :param x_request_id: 
        :type x_request_id: str
        """
        
        super().__init__()

        self._actions = None
        self._actions_count = None
        self._tags = None
        self._cluster_id = None
        self._cluster_name = None
        self._cluster_alias = None
        self._status = None
        self._datastore = None
        self._availability_zone = None
        self._created_at = None
        self._updated_at = None
        self._vpc_id = None
        self._subnet_id = None
        self._security_group_id = None
        self._x_request_id = None
        self.discriminator = None

        if actions is not None:
            self.actions = actions
        if actions_count is not None:
            self.actions_count = actions_count
        if tags is not None:
            self.tags = tags
        if cluster_id is not None:
            self.cluster_id = cluster_id
        if cluster_name is not None:
            self.cluster_name = cluster_name
        if cluster_alias is not None:
            self.cluster_alias = cluster_alias
        if status is not None:
            self.status = status
        if datastore is not None:
            self.datastore = datastore
        if availability_zone is not None:
            self.availability_zone = availability_zone
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at
        if vpc_id is not None:
            self.vpc_id = vpc_id
        if subnet_id is not None:
            self.subnet_id = subnet_id
        if security_group_id is not None:
            self.security_group_id = security_group_id
        if x_request_id is not None:
            self.x_request_id = x_request_id

    @property
    def actions(self):
        r"""Gets the actions of this ShowClusterDetailResponse.

        **参数解释**：集群当前正在执行的动作，或最近一次失败后尚未清除的失败记录，用于判断集群是否处于变更中。 **约束限制**：不涉及。 **取值范围**： - ADD_DISK：正在为集群增加磁盘（仅 StarRocks 支持）。 - RESIZING_DISK：正在扩容已有磁盘的容量。 - RESIZING_FLAVOR：正在变更节点规格。 - GROWING：正在扩容节点。 - GROWING_CLUSTER_RESOURCES：正在创建冷热分离所需的资源。 - SCALE_INING：正在缩容节点。 - SHRINKING：缩容后正在进行数据迁移。 - VIRTUAL_CLUSTER_UPDATING：正在变更虚拟集群配置（ClickHouse、Doris）。 - COPIER_TASK_EXECUTING：正在执行数据迁移任务（ClickHouse 副本搬运）。 - MODIFY_MOVE_FACTOR：正在修改 ClickHouse 副本迁移系数。 - DORIS_MODIFY_SETTING：正在修改 Doris 集群参数。 - BACKING_UP_SNAPSHOT：正在创建备份。 - RESTORING_SNAPSHOT：正在从备份恢复数据。 - CREATING_CATALOG_CONNECT：正在创建 StarRocks 外部 Catalog 连接。 - DELETING_CATALOG_CONNECT：正在删除 StarRocks 外部 Catalog 连接。 - STORAGE_OPERATING：正在执行磁盘挂载、卸载等存储操作。 - REBOOTING：正在重启节点。 - RESTART_INSTANCE_ACTION：正在重启单个实例。 - CREATING：集群仍在创建过程中。 - ADD_DISK_FAILED：上一次增加磁盘失败，记录未清除。 - RESIZING_DISK_FAILURE：上一次磁盘扩容失败，记录未清除。 - RESIZING_FLAVOR_FAILURE：上一次规格变更失败，记录未清除。 - GROWING_CLUSTER_RESOURCES_FAILURE：上一次冷热分离资源创建失败，记录未清除。 - VIRTUAL_CLUSTER_UPDATING_FAILURE：上一次虚拟集群配置变更失败，记录未清除。 - MODIFY_MOVE_FACTOR_FAILED：上一次副本迁移系数修改失败，记录未清除。 - STORAGE_ACTION_FAILED：上一次存储操作失败，记录未清除。 - RESTART_INSTANCE_FAILURE：上一次实例重启失败，记录未清除。 - SHRINKING_FAILED：上一次缩容或数据迁移失败，记录未清除。 - CLUSTER_CREATE_ECS_FAILED：集群创建时 ECS 资源创建失败。 - CLUSTER_CREATE_OBS_FAILED：集群创建时 OBS 资源创建失败。 - CLUSTER_CREATE_PORT_FAILED：集群创建时端口申请失败。 - CLUSTER_CREATE_SERVER_GROUP_FAILED：集群创建时云服务器组创建失败。 **默认取值**：不涉及。

        :return: The actions of this ShowClusterDetailResponse.
        :rtype: list[str]
        """
        return self._actions

    @actions.setter
    def actions(self, actions):
        r"""Sets the actions of this ShowClusterDetailResponse.

        **参数解释**：集群当前正在执行的动作，或最近一次失败后尚未清除的失败记录，用于判断集群是否处于变更中。 **约束限制**：不涉及。 **取值范围**： - ADD_DISK：正在为集群增加磁盘（仅 StarRocks 支持）。 - RESIZING_DISK：正在扩容已有磁盘的容量。 - RESIZING_FLAVOR：正在变更节点规格。 - GROWING：正在扩容节点。 - GROWING_CLUSTER_RESOURCES：正在创建冷热分离所需的资源。 - SCALE_INING：正在缩容节点。 - SHRINKING：缩容后正在进行数据迁移。 - VIRTUAL_CLUSTER_UPDATING：正在变更虚拟集群配置（ClickHouse、Doris）。 - COPIER_TASK_EXECUTING：正在执行数据迁移任务（ClickHouse 副本搬运）。 - MODIFY_MOVE_FACTOR：正在修改 ClickHouse 副本迁移系数。 - DORIS_MODIFY_SETTING：正在修改 Doris 集群参数。 - BACKING_UP_SNAPSHOT：正在创建备份。 - RESTORING_SNAPSHOT：正在从备份恢复数据。 - CREATING_CATALOG_CONNECT：正在创建 StarRocks 外部 Catalog 连接。 - DELETING_CATALOG_CONNECT：正在删除 StarRocks 外部 Catalog 连接。 - STORAGE_OPERATING：正在执行磁盘挂载、卸载等存储操作。 - REBOOTING：正在重启节点。 - RESTART_INSTANCE_ACTION：正在重启单个实例。 - CREATING：集群仍在创建过程中。 - ADD_DISK_FAILED：上一次增加磁盘失败，记录未清除。 - RESIZING_DISK_FAILURE：上一次磁盘扩容失败，记录未清除。 - RESIZING_FLAVOR_FAILURE：上一次规格变更失败，记录未清除。 - GROWING_CLUSTER_RESOURCES_FAILURE：上一次冷热分离资源创建失败，记录未清除。 - VIRTUAL_CLUSTER_UPDATING_FAILURE：上一次虚拟集群配置变更失败，记录未清除。 - MODIFY_MOVE_FACTOR_FAILED：上一次副本迁移系数修改失败，记录未清除。 - STORAGE_ACTION_FAILED：上一次存储操作失败，记录未清除。 - RESTART_INSTANCE_FAILURE：上一次实例重启失败，记录未清除。 - SHRINKING_FAILED：上一次缩容或数据迁移失败，记录未清除。 - CLUSTER_CREATE_ECS_FAILED：集群创建时 ECS 资源创建失败。 - CLUSTER_CREATE_OBS_FAILED：集群创建时 OBS 资源创建失败。 - CLUSTER_CREATE_PORT_FAILED：集群创建时端口申请失败。 - CLUSTER_CREATE_SERVER_GROUP_FAILED：集群创建时云服务器组创建失败。 **默认取值**：不涉及。

        :param actions: The actions of this ShowClusterDetailResponse.
        :type actions: list[str]
        """
        self._actions = actions

    @property
    def actions_count(self):
        r"""Gets the actions_count of this ShowClusterDetailResponse.

        **参数解释**：最近一次规格变更或容量变更的结果记录，用于提示变更失败的节点数量。 **约束限制**：不涉及。 **取值范围**：数组元素格式为「成功节点数,失败节点数」，例如 3,1 表示成功 3 个节点、失败 1 个节点； 仅当 actions 中包含 RESIZING_FLAVOR_FAILURE 或 RESIZING_DISK_FAILURE 时该记录才有实际展示意义； - 未发生过变更或记录已清理时返回空数组。 **默认取值**：不涉及。

        :return: The actions_count of this ShowClusterDetailResponse.
        :rtype: list[str]
        """
        return self._actions_count

    @actions_count.setter
    def actions_count(self, actions_count):
        r"""Sets the actions_count of this ShowClusterDetailResponse.

        **参数解释**：最近一次规格变更或容量变更的结果记录，用于提示变更失败的节点数量。 **约束限制**：不涉及。 **取值范围**：数组元素格式为「成功节点数,失败节点数」，例如 3,1 表示成功 3 个节点、失败 1 个节点； 仅当 actions 中包含 RESIZING_FLAVOR_FAILURE 或 RESIZING_DISK_FAILURE 时该记录才有实际展示意义； - 未发生过变更或记录已清理时返回空数组。 **默认取值**：不涉及。

        :param actions_count: The actions_count of this ShowClusterDetailResponse.
        :type actions_count: list[str]
        """
        self._actions_count = actions_count

    @property
    def tags(self):
        r"""Gets the tags of this ShowClusterDetailResponse.

        **参数解释**：集群的标签列表。 **约束限制**：不涉及。 **取值范围**：数组元素为标签键值对，见 ResourceTag；无标签时返回空数组。 **默认取值**：不涉及。

        :return: The tags of this ShowClusterDetailResponse.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.ResourceTag`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this ShowClusterDetailResponse.

        **参数解释**：集群的标签列表。 **约束限制**：不涉及。 **取值范围**：数组元素为标签键值对，见 ResourceTag；无标签时返回空数组。 **默认取值**：不涉及。

        :param tags: The tags of this ShowClusterDetailResponse.
        :type tags: list[:class:`huaweicloudsdkcloudtable.v3.ResourceTag`]
        """
        self._tags = tags

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ShowClusterDetailResponse.

        **参数解释**：集群ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The cluster_id of this ShowClusterDetailResponse.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ShowClusterDetailResponse.

        **参数解释**：集群ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param cluster_id: The cluster_id of this ShowClusterDetailResponse.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def cluster_name(self):
        r"""Gets the cluster_name of this ShowClusterDetailResponse.

        **参数解释**：集群名称。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The cluster_name of this ShowClusterDetailResponse.
        :rtype: str
        """
        return self._cluster_name

    @cluster_name.setter
    def cluster_name(self, cluster_name):
        r"""Sets the cluster_name of this ShowClusterDetailResponse.

        **参数解释**：集群名称。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param cluster_name: The cluster_name of this ShowClusterDetailResponse.
        :type cluster_name: str
        """
        self._cluster_name = cluster_name

    @property
    def cluster_alias(self):
        r"""Gets the cluster_alias of this ShowClusterDetailResponse.

        **参数解释**：集群别名，用于控制台展示。 **约束限制**：不涉及。 **取值范围**：长度 4-32 个字符，以字母开头，只允许字母、数字与连字符；集群未设置别名时不返回该字段。 **默认取值**：不涉及。

        :return: The cluster_alias of this ShowClusterDetailResponse.
        :rtype: str
        """
        return self._cluster_alias

    @cluster_alias.setter
    def cluster_alias(self, cluster_alias):
        r"""Sets the cluster_alias of this ShowClusterDetailResponse.

        **参数解释**：集群别名，用于控制台展示。 **约束限制**：不涉及。 **取值范围**：长度 4-32 个字符，以字母开头，只允许字母、数字与连字符；集群未设置别名时不返回该字段。 **默认取值**：不涉及。

        :param cluster_alias: The cluster_alias of this ShowClusterDetailResponse.
        :type cluster_alias: str
        """
        self._cluster_alias = cluster_alias

    @property
    def status(self):
        r"""Gets the status of this ShowClusterDetailResponse.

        **参数解释**：集群状态。 **约束限制**：不涉及。 **取值范围**：ACTIVE（运行中）、BUILD（创建中）、DELETE（已删除）、DOWN（不可用）、ERROR（异常）、PENDING_DELETE（删除中）、 PENDING_UPDATE（变更中）、UNKNOWN（状态未知）。 **默认取值**：不涉及。

        :return: The status of this ShowClusterDetailResponse.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ShowClusterDetailResponse.

        **参数解释**：集群状态。 **约束限制**：不涉及。 **取值范围**：ACTIVE（运行中）、BUILD（创建中）、DELETE（已删除）、DOWN（不可用）、ERROR（异常）、PENDING_DELETE（删除中）、 PENDING_UPDATE（变更中）、UNKNOWN（状态未知）。 **默认取值**：不涉及。

        :param status: The status of this ShowClusterDetailResponse.
        :type status: str
        """
        self._status = status

    @property
    def datastore(self):
        r"""Gets the datastore of this ShowClusterDetailResponse.

        :return: The datastore of this ShowClusterDetailResponse.
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ClusterDatastore`
        """
        return self._datastore

    @datastore.setter
    def datastore(self, datastore):
        r"""Sets the datastore of this ShowClusterDetailResponse.

        :param datastore: The datastore of this ShowClusterDetailResponse.
        :type datastore: :class:`huaweicloudsdkcloudtable.v3.ClusterDatastore`
        """
        self._datastore = datastore

    @property
    def availability_zone(self):
        r"""Gets the availability_zone of this ShowClusterDetailResponse.

        **参数解释**：集群所在可用区。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符，取值见可用区查询接口。 **默认取值**：不涉及。

        :return: The availability_zone of this ShowClusterDetailResponse.
        :rtype: str
        """
        return self._availability_zone

    @availability_zone.setter
    def availability_zone(self, availability_zone):
        r"""Sets the availability_zone of this ShowClusterDetailResponse.

        **参数解释**：集群所在可用区。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符，取值见可用区查询接口。 **默认取值**：不涉及。

        :param availability_zone: The availability_zone of this ShowClusterDetailResponse.
        :type availability_zone: str
        """
        self._availability_zone = availability_zone

    @property
    def created_at(self):
        r"""Gets the created_at of this ShowClusterDetailResponse.

        **参数解释**：集群创建时间。 **约束限制**：不涉及。 **取值范围**：符合 yyyy-MM-dd'T'HH:mm:ss 格式的时间字符串。 **默认取值**：不涉及。

        :return: The created_at of this ShowClusterDetailResponse.
        :rtype: str
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ShowClusterDetailResponse.

        **参数解释**：集群创建时间。 **约束限制**：不涉及。 **取值范围**：符合 yyyy-MM-dd'T'HH:mm:ss 格式的时间字符串。 **默认取值**：不涉及。

        :param created_at: The created_at of this ShowClusterDetailResponse.
        :type created_at: str
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this ShowClusterDetailResponse.

        **参数解释**：集群最近更新时间。 **约束限制**：不涉及。 **取值范围**：符合 yyyy-MM-dd'T'HH:mm:ss 格式的时间字符串。 **默认取值**：不涉及，无更新记录时取创建时间。

        :return: The updated_at of this ShowClusterDetailResponse.
        :rtype: str
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this ShowClusterDetailResponse.

        **参数解释**：集群最近更新时间。 **约束限制**：不涉及。 **取值范围**：符合 yyyy-MM-dd'T'HH:mm:ss 格式的时间字符串。 **默认取值**：不涉及，无更新记录时取创建时间。

        :param updated_at: The updated_at of this ShowClusterDetailResponse.
        :type updated_at: str
        """
        self._updated_at = updated_at

    @property
    def vpc_id(self):
        r"""Gets the vpc_id of this ShowClusterDetailResponse.

        **参数解释**：虚拟私有云ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The vpc_id of this ShowClusterDetailResponse.
        :rtype: str
        """
        return self._vpc_id

    @vpc_id.setter
    def vpc_id(self, vpc_id):
        r"""Sets the vpc_id of this ShowClusterDetailResponse.

        **参数解释**：虚拟私有云ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param vpc_id: The vpc_id of this ShowClusterDetailResponse.
        :type vpc_id: str
        """
        self._vpc_id = vpc_id

    @property
    def subnet_id(self):
        r"""Gets the subnet_id of this ShowClusterDetailResponse.

        **参数解释**：子网ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The subnet_id of this ShowClusterDetailResponse.
        :rtype: str
        """
        return self._subnet_id

    @subnet_id.setter
    def subnet_id(self, subnet_id):
        r"""Sets the subnet_id of this ShowClusterDetailResponse.

        **参数解释**：子网ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param subnet_id: The subnet_id of this ShowClusterDetailResponse.
        :type subnet_id: str
        """
        self._subnet_id = subnet_id

    @property
    def security_group_id(self):
        r"""Gets the security_group_id of this ShowClusterDetailResponse.

        **参数解释**：安全组ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The security_group_id of this ShowClusterDetailResponse.
        :rtype: str
        """
        return self._security_group_id

    @security_group_id.setter
    def security_group_id(self, security_group_id):
        r"""Sets the security_group_id of this ShowClusterDetailResponse.

        **参数解释**：安全组ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param security_group_id: The security_group_id of this ShowClusterDetailResponse.
        :type security_group_id: str
        """
        self._security_group_id = security_group_id

    @property
    def x_request_id(self):
        r"""Gets the x_request_id of this ShowClusterDetailResponse.

        :return: The x_request_id of this ShowClusterDetailResponse.
        :rtype: str
        """
        return self._x_request_id

    @x_request_id.setter
    def x_request_id(self, x_request_id):
        r"""Sets the x_request_id of this ShowClusterDetailResponse.

        :param x_request_id: The x_request_id of this ShowClusterDetailResponse.
        :type x_request_id: str
        """
        self._x_request_id = x_request_id

    def to_dict(self):
        import warnings
        warnings.warn("ShowClusterDetailResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ShowClusterDetailResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
